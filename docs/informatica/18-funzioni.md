# Funzioni

Una funzione è un blocco di istruzioni con un nome, che riceve dei dati, fa un lavoro e restituisce un risultato. Finora le abbiamo solo usate (`print`, `len`, `round`, `sqrt`); questo capitolo spiega come scriverle. Le funzioni sono lo strumento principale per spezzare un programma in pezzi piccoli, ciascuno comprensibile e collaudabile da solo.

!!! note "Prerequisiti"
    [Il ciclo for e gli algoritmi con i cicli](16-ciclo-for-e-algoritmi-con-cicli.md) · [Variabili e aritmetica](10-variabili-e-aritmetica.md)

---

## 1. Che cosa succede in una chiamata

Quando si scrive `max(14, 31, 9)`:

1. il programma **chiama** (o invoca) la funzione `round`, passandole tre **argomenti**, `14`, `31` e `9`;
2. il programma si sospende mentre la funzione esegue le sue istruzioni;
3. la funzione termina e **restituisce** un valore, `31`, che prende il posto della chiamata nell'espressione;
4. il programma riprende dal punto in cui si era fermato.

Per usare `max` non serve sapere **come** confronta i valori: basta sapere che cosa vuole in ingresso e che cosa restituisce. In questo senso una funzione è una **scatola nera**, come il termostato di casa: si imposta la temperatura e il riscaldamento si regola, senza conoscere il circuito interno.

```mermaid
flowchart LR
    A["argomenti<br/>14, 31, 9"] --> F["max"] --> R["valore restituito<br/>31"]
```

Una funzione può avere zero, uno o più argomenti, e restituisce **un solo** valore (che però può essere un contenitore con più dati, [capitolo 19](19-parametri-visibilita-e-moduli.md)).

Chi **scrive** una funzione la progetta allo stesso modo: prima si decide l'interfaccia (nome, argomenti, valore restituito), poi si scrive l'interno. Chi la userà non dovrà mai guardarci dentro.

Le funzioni già pronte si trovano a tre livelli: quelle **predefinite** (sempre disponibili, come `len`); quelle dei **moduli della libreria standard**, da importare (come `math.sqrt`); quelle delle **librerie esterne**, da installare e poi importare ([capitolo 10](10-variabili-e-aritmetica.md)).

---

## 2. Definire una funzione

Una funzione che calcola il volume di un cilindro, dati raggio e altezza, $V = \pi r^2 h$:

```python
from math import pi

def volume_cilindro(raggio, altezza):
    area_base = pi * raggio ** 2
    volume = area_base * altezza
    return volume
```

!!! tip "Da ricordare"
    ```text
    def nome_funzione(parametro1, parametro2, …):
        istruzioni del corpo
        return valore
    ```
    - `def` apre un'istruzione composta: l'intestazione finisce con `:` e il corpo è indentato.
    - I **parametri** sono variabili che, a ogni chiamata, ricevono i valori degli argomenti.
    - `return` termina la funzione e restituisce il valore a chi l'ha chiamata.

Il nome segue le stesse regole delle variabili. Conviene un verbo o una descrizione del risultato: `volume_cilindro`, `calcola_media`, `e_bisestile`.

### 2.1 Chiamare la funzione

Definire una funzione non la esegue: crea solo il nome. Le istruzioni del corpo vengono eseguite a ogni **chiamata**.

```python
v1 = volume_cilindro(2, 10)        # raggio 2, altezza 10
v2 = volume_cilindro(0.5, 3)
print(f"{v1:.2f} {v2:.2f}")        # 125.66 2.36
```

Che cosa succede in `volume_cilindro(2, 10)`:

1. i parametri vengono creati e ricevono gli argomenti: `raggio = 2`, `altezza = 10`;
2. si eseguono le istruzioni del corpo;
3. `return volume` restituisce il valore, che viene assegnato a `v1`;
4. le variabili della funzione (`raggio`, `altezza`, `area_base`, `volume`) spariscono.

### 2.2 Prima si definisce, poi si chiama

Python esegue il file dall'alto in basso. Chiamare una funzione prima della sua definizione è un errore:

```python
print(doppio(4))        # NameError: name 'doppio' is not defined

def doppio(x):
    return 2 * x
```

Una funzione **può** invece chiamarne un'altra definita più in basso, purché la chiamata avvenga dopo che entrambe sono state definite. È proprio ciò che permette la funzione `main` del §6.

---

## 3. Commentare una funzione

Chi usa una funzione deve sapere che cosa fa senza leggerne il codice. La convenzione Python è una **docstring**: una stringa fra tre virgolette subito dopo l'intestazione, che descrive lo scopo, i parametri e il valore restituito.

```python
def volume_cilindro(raggio, altezza):
    """Calcola il volume di un cilindro.

    raggio: raggio di base, un numero non negativo
    altezza: altezza, un numero non negativo
    restituisce: il volume, nella stessa unità di misura al cubo
    """
    return pi * raggio ** 2 * altezza
```

Le docstring vengono lette dagli IDE, che le mostrano quando si scrive il nome della funzione, e dalla funzione `help`: `help(volume_cilindro)` stampa la descrizione.

---

## 4. Come si progetta una funzione

1. **Descrivere** in una frase che cosa deve fare.
2. **Elencare gli ingressi**: diventano i parametri. Che tipo hanno? Quali valori sono ammessi?
3. **Stabilire il risultato** e il suo tipo.
4. **Scrivere lo pseudocodice** del corpo.
5. **Implementare** il corpo.
6. **Collaudare** la funzione **da sola**, prima di usarla nel programma.

### 4.1 Collaudare una funzione

Un file che contiene solo la definizione non stampa nulla quando lo si esegue: la funzione viene definita ma mai chiamata. Per provarla si aggiungono delle chiamate con valori di cui si conosce il risultato:

```python
print(volume_cilindro(1, 1))      # atteso: π ≈ 3.14159
print(volume_cilindro(2, 10))     # atteso: 40π ≈ 125.66
print(volume_cilindro(0, 5))      # atteso: 0
```

Collaudare una funzione isolata dal resto del programma si chiama **test di unità** (*unit test*). Funzioni piccole sono facili da collaudare a fondo; un programma fatto di funzioni collaudate ha molte meno sorprese.

---

## 5. Il valore restituito

### 5.1 Più istruzioni `return`

Una funzione può avere più `return`, per esempio uno per ramo di un `if`. Il primo che viene eseguito termina la funzione.

```python
def segno(x):
    if x > 0:
        return 1
    elif x < 0:
        return -1
    else:
        return 0
```

Un'alternativa è usare una variabile per il risultato e un solo `return` alla fine: è una questione di stile, purché il codice sia leggibile.

!!! warning "Attenzione"
    Ogni percorso possibile deve arrivare a un `return`. Questa funzione dimentica un caso:
    ```python
    def descrizione_voto(voto):
        if voto >= 18:
            return "promosso"
        elif voto >= 0:
            return "respinto"
    ```
    Con un voto negativo nessun `return` viene eseguito, e la funzione restituisce il valore speciale `None`. Un `print(descrizione_voto(-3))` stampa `None` senza alcun errore: un difetto silenzioso, difficile da trovare.

### 5.2 Funzioni che non restituiscono nulla

Alcune funzioni non calcolano un risultato ma **fanno** qualcosa, per esempio stampare:

```python
def stampa_cornice(testo):
    """Stampa il testo dentro una cornice di asterischi."""
    larghezza = len(testo) + 4
    print("*" * larghezza)
    print("* " + testo + " *")
    print("*" * larghezza)

stampa_cornice("Benvenuti")
```

```text
*************
* Benvenuti *
*************
```

Una funzione così non ha `return`, oppure ha un `return` senza valore per uscire in anticipo:

```python
def stampa_cornice(testo):
    if testo == "":
        return            # niente da stampare: si esce subito
    ...
```

In entrambi i casi Python restituisce `None`. La chiamata si usa come un'istruzione a sé (`stampa_cornice("Ciao")`), non dentro un'espressione.

!!! warning "Attenzione"
    Stampare un risultato e restituirlo sono cose diverse. Una funzione che fa `print(volume)` invece di `return volume` mostra il numero sullo schermo, ma chi la chiama riceve `None` e non può usarlo in un calcolo. Le funzioni di calcolo devono **restituire**; la stampa si lascia a chi le chiama.

---

## 6. La funzione `main`

Quando un programma è fatto di funzioni, conviene che **tutte** le istruzioni stiano dentro funzioni, comprese quelle del programma principale. Per convenzione la funzione da cui parte tutto si chiama `main`, e l'ultima riga del file la chiama:

```python
from math import pi

def main():
    r = float(input("Raggio: "))
    h = float(input("Altezza: "))
    print(f"Volume: {volume_cilindro(r, h):.2f}")

def volume_cilindro(raggio, altezza):
    """Restituisce il volume del cilindro di raggio e altezza dati."""
    return pi * raggio ** 2 * altezza

main()
```

`main` usa `volume_cilindro`, che è definita più in basso: funziona perché quando l'ultima riga chiama `main`, Python ha già letto tutte le definizioni. Così il programma principale sta in cima e si legge per primo, e le funzioni di supporto seguono.

Spesso l'ultima riga si scrive in questa forma:

```python
if __name__ == "__main__":
    main()
```

Il significato è spiegato nel [capitolo 19](19-parametri-visibilita-e-moduli.md), a proposito dei moduli. I nomi che iniziano e finiscono con due trattini bassi, come `__name__`, sono riservati a Python: in gergo si chiamano nomi *dunder* (*double underscore*), e non vanno usati per le proprie variabili.

---

## 7. Funzioni riutilizzabili

Quando lo stesso calcolo compare più volte con valori diversi, è il segnale che serve una funzione. Questo programma chiede tre voti, ciascuno con il suo controllo:

```python
scritto = int(input("Voto dello scritto (0-30): "))
while scritto < 0 or scritto > 30:
    scritto = int(input("Valore non valido. Voto dello scritto (0-30): "))

orale = int(input("Voto dell'orale (0-30): "))
while orale < 0 or orale > 30:
    orale = int(input("Valore non valido. Voto dell'orale (0-30): "))

progetto = int(input("Punti del progetto (0-5): "))
while progetto < 0 or progetto > 5:
    progetto = int(input("Valore non valido. Punti del progetto (0-5): "))
```

I tre blocchi differiscono solo per il testo della domanda e per i limiti. Questi diventano i parametri:

```python
def leggi_intero(domanda, minimo, massimo):
    """Chiede un intero finché non è compreso fra minimo e massimo, e lo restituisce."""
    valore = int(input(f"{domanda} ({minimo}-{massimo}): "))
    while valore < minimo or valore > massimo:
        print("Valore non valido.")
        valore = int(input(f"{domanda} ({minimo}-{massimo}): "))
    return valore

scritto = leggi_intero("Voto dello scritto", 0, 30)
orale = leggi_intero("Voto dell'orale", 0, 30)
progetto = leggi_intero("Punti del progetto", 0, 5)
```

Il programma è più corto, e se il controllo va migliorato (per esempio per gestire un input non numerico, [capitolo 25](25-eccezioni.md)) si modifica un solo punto.

!!! tip "Da ricordare"
    Codice ripetuto con piccole variazioni → una funzione, con le variazioni come parametri.

---

## Esercizi

1. Scrivere una funzione `media3(a, b, c)` che restituisca la media di tre numeri, e collaudarla con tre casi di prova.

    ??? question "Soluzione"
        ```python
        def media3(a, b, c):
            """Restituisce la media aritmetica di a, b e c."""
            return (a + b + c) / 3

        print(media3(1, 2, 3))     # 2.0
        print(media3(5, 5, 5))     # 5.0
        print(media3(-1, 0, 4))    # 1.0
        ```

2. Scrivere una funzione `e_bisestile(anno)` che restituisca `True` se l'anno è bisestile, e una funzione `giorni_nel_mese(mese, anno)` che la usi.

    ??? question "Soluzione"
        ```python
        def e_bisestile(anno):
            return (anno % 4 == 0 and anno % 100 != 0) or anno % 400 == 0

        def giorni_nel_mese(mese, anno):
            if mese == 2:
                if e_bisestile(anno):
                    return 29
                return 28
            if mese == 4 or mese == 6 or mese == 9 or mese == 11:
                return 30
            return 31
        ```
        `e_bisestile` restituisce direttamente il valore della condizione: non serve un `if` che restituisca `True` o `False`.

3. Che cosa stampa questo programma? Perché?

    ```python
    def quadrato(x):
        print(x * x)

    y = quadrato(4) + 1
    ```

    ??? question "Soluzione"
        Stampa `16` e poi si ferma con un `TypeError`: `quadrato` stampa ma non restituisce nulla, quindi `quadrato(4)` vale `None`, e `None + 1` non ha senso. Va sostituito `print(x * x)` con `return x * x`.

4. Scrivere una funzione `conta_carattere(testo, carattere)` che restituisca quante volte il carattere compare nel testo, senza usare il metodo `count`.

    ??? question "Soluzione"
        ```python
        def conta_carattere(testo, carattere):
            conta = 0
            for c in testo:
                if c == carattere:
                    conta = conta + 1
            return conta
        ```

5. Scrivere una funzione `riga_tabella(nome, quantita, prezzo)` che restituisca (non stampi) una stringa formattata con il nome allineato a sinistra su 15 caratteri, la quantità a destra su 4 e il totale `quantita * prezzo` a destra su 9 con 2 decimali. Usarla per stampare tre righe.

    ??? question "Soluzione"
        ```python
        def riga_tabella(nome, quantita, prezzo):
            return f"{nome:<15}{quantita:>4}{quantita * prezzo:>9.2f}"

        print(riga_tabella("Matite", 12, 0.35))
        print(riga_tabella("Gomme", 3, 0.9))
        print(riga_tabella("Righello", 1, 2.5))
        ```

6. Trovare l'errore: per quali valori la funzione restituisce `None`?

    ```python
    def fascia_eta(eta):
        if eta < 14:
            return "bambino"
        elif eta < 18:
            return "ragazzo"
        elif eta > 18:
            return "adulto"
    ```

    ??? question "Soluzione"
        Per `eta == 18`: nessuna condizione è vera. L'ultimo ramo dovrebbe essere `else:` (o `elif eta >= 18:`).

---

!!! note "Vedi anche"
    [Parametri, visibilità e moduli](19-parametri-visibilita-e-moduli.md) — come i valori entrano nelle funzioni, dove sono visibili le variabili e come si divide un programma in più file.
