# Insiemi

Un **insieme** (`set`) è una collezione di valori **senza ripetizioni** e **senza ordine**, come gli insiemi della matematica. Serve quando interessa solo sapere *quali* elementi ci sono: le persone iscritte a un corso, le lettere usate in una parola, i codici già visti. In cambio della rinuncia all'ordine, la domanda «questo elemento c'è?» ha una risposta immediata, anche con milioni di elementi.

!!! note "Prerequisiti"
    [Tuple e comprehension](22-tuple-e-comprehension.md)

---

## 1. Creare un insieme

```python
nuoto = {"Ada", "Bruno", "Carla", "Dario"}
vocali = set("aeiou")                   # da una qualunque sequenza
codici = set([104, 221, 104, 87])       # {104, 221, 87}: i doppioni spariscono
vuoto = set()
```

!!! warning "Attenzione"
    `{}` **non** è un insieme vuoto ma un dizionario vuoto ([capitolo 27](27-dizionari.md)). L'insieme vuoto si scrive `set()`.

Gli elementi devono essere **immutabili**: numeri, stringhe e tuple (se a loro volta contengono solo valori immutabili) sì; liste, insiemi e dizionari no (`{[1, 2]}` dà `TypeError`). Il motivo è che l'insieme decide dove conservare un elemento in base al suo valore, e un valore che cambia si «perderebbe».

### 1.1 Nessun ordine, nessun indice

Un insieme non ha posizioni: `nuoto[0]` è un errore. Lo si scorre con un `for`, ma l'ordine in cui escono gli elementi non è quello di inserimento ed è imprevedibile. Se serve un ordine, si usa `sorted`, che restituisce una **lista** ordinata:

```python
for nome in sorted(nuoto):
    print(nome)
```

`len(nuoto)` dà il numero di elementi; `min`, `max`, `sum` funzionano come sulle liste.

---

## 2. Aggiungere, togliere, cercare

| operazione | effetto |
| --- | --- |
| `s.add(x)` | aggiunge `x`; se c'è già, non cambia nulla |
| `s.discard(x)` | toglie `x`; se non c'è, non fa nulla |
| `s.remove(x)` | toglie `x`; se non c'è, solleva `KeyError` |
| `s.clear()` | svuota l'insieme |
| `x in s`, `x not in s` | appartenenza |

```python
nuoto.add("Elena")
nuoto.add("Ada")                 # già presente: nessun effetto
nuoto.discard("Zeno")            # assente: nessun effetto
print("Bruno" in nuoto)          # True
```

Il test `in` è il punto di forza degli insiemi. Su una lista, `x in lista` è una ricerca lineare che guarda gli elementi uno per uno ([capitolo 21](21-algoritmi-sulle-liste.md)); su un insieme richiede un tempo praticamente costante, indipendente dalla dimensione.

---

## 3. Operazioni fra insiemi

Gli iscritti a due corsi:

```python
nuoto  = {"Ada", "Bruno", "Carla", "Dario"}
tennis = {"Carla", "Dario", "Elena"}
```

```text
        nuoto                  tennis
   ┌─────────────┬───────────┬──────────┐
   │ Ada  Bruno  │ Carla     │  Elena   │
   │             │ Dario     │          │
   └─────────────┴───────────┴──────────┘
     solo nuoto    entrambi    solo tennis
```

| operazione | metodo | operatore | risultato |
| --- | --- | --- | --- |
| unione | `nuoto.union(tennis)` | `nuoto | tennis` | tutti: Ada, Bruno, Carla, Dario, Elena |
| intersezione | `nuoto.intersection(tennis)` | `nuoto & tennis` | in entrambi: Carla, Dario |
| differenza | `nuoto.difference(tennis)` | `nuoto - tennis` | solo nuoto: Ada, Bruno |
| differenza simmetrica | `nuoto.symmetric_difference(tennis)` | `nuoto ^ tennis` | in uno solo: Ada, Bruno, Elena |

Tutte restituiscono un **nuovo** insieme e lasciano intatti gli originali. La differenza non è simmetrica: `tennis - nuoto` è `{"Elena"}`.

Per i confronti:

| espressione | vero se |
| --- | --- |
| `a == b` | stessi elementi (l'ordine non esiste) |
| `a.issubset(b)` oppure `a <= b` | ogni elemento di `a` è in `b` |
| `a.issuperset(b)` oppure `a >= b` | ogni elemento di `b` è in `a` |
| `a.isdisjoint(b)` | nessun elemento in comune |

Metodi e operatori sono equivalenti; i nomi dei metodi sono più leggibili per chi non ricorda i simboli.

---

## 4. Quando usare un insieme

### 4.1 Eliminare i doppioni

```python
visite = ["u17", "u03", "u17", "u42", "u03", "u17"]
print(len(set(visite)))          # 3 utenti diversi
```

Se però serve conservare l'ordine della prima comparsa, l'insieme da solo non basta: si costruisce una lista e si usa un insieme per ricordare che cosa si è già visto.

```python
visti = set()
in_ordine = []
for u in visite:
    if u not in visti:
        visti.add(u)
        in_ordine.append(u)
print(in_ordine)                 # ['u17', 'u03', 'u42']
```

È la versione veloce dell'esercizio 5 del [capitolo 21](21-algoritmi-sulle-liste.md): il test `u not in visti` è immediato, mentre `u not in in_ordine` scorrerebbe la lista ogni volta.

### 4.2 Confrontare due raccolte

Una frase è un **pangramma** se contiene tutte le lettere dell'alfabeto. Con gli insiemi il controllo è una differenza:

```python
ALFABETO = set("abcdefghilmnopqrstuvz")        # le 21 lettere italiane

def lettere_mancanti(frase):
    usate = set(frase.lower())
    return ALFABETO - usate

print(sorted(lettere_mancanti("Quel vituperabile xenofobo zelante assaggia il whisky ed esclama: alleluja!")))
print(sorted(lettere_mancanti("Ciao a tutti")))
```

```text
[]
['b', 'd', 'e', 'f', 'g', 'h', 'l', 'm', 'n', 'p', 'q', 'r', 's', 'v', 'z']
```

Non serve togliere spazi e punteggiatura: finiscono in `usate`, ma non essendo in `ALFABETO` non influiscono sulla differenza.

### 4.3 Quando non usarli

Un insieme non va bene se contano l'**ordine** degli elementi (una classifica, una serie di misure nel tempo), le **ripetizioni** (i voti di una classe, dove due 7 sono due studenti) o se servono **dati associati** a ogni elemento (le ore di ogni iscritto: serve un dizionario).

---

## Esercizi

1. Che cosa vale ciascuna espressione?
    (a) `len(set("banana"))`; (b) `{1, 2, 3} & {2, 3, 4}`; (c) `{1, 2} <= {1, 2, 3}`; (d) `{1, 2} - {2, 3}`; (e) `set([3, 1, 2]) == {1, 2, 3}`.

    ??? question "Soluzione"
        (a) 3 (`b`, `a`, `n`); (b) `{2, 3}`; (c) `True`; (d) `{1}`; (e) `True`.

2. Scrivere una funzione `in_comune(parola1, parola2)` che restituisce, in ordine alfabetico, le lettere presenti in entrambe le parole.

    ??? question "Soluzione"
        ```python
        def in_comune(parola1, parola2):
            return sorted(set(parola1) & set(parola2))

        print(in_comune("montagna", "tramonto"))    # ['a', 'm', 'n', 'o', 't']
        ```

3. Un file contiene un numero di targa per riga, una riga per ogni passaggio da un varco. Scrivere un programma che stampa quanti veicoli diversi sono passati e quali sono passati più di una volta.

    ??? question "Soluzione"
        ```python
        visti = set()
        ripetuti = set()
        with open("passaggi.txt", encoding="utf-8") as f:
            for riga in f:
                targa = riga.strip()
                if targa in visti:
                    ripetuti.add(targa)
                else:
                    visti.add(targa)
        print(len(visti), "veicoli diversi")
        print("Più passaggi:", sorted(ripetuti))
        ```
        Usare un insieme anche per `ripetuti` evita di elencare tre volte un veicolo passato quattro volte.

4. Un esame ha due appelli. Date le liste degli iscritti a ciascuno, stampare chi si è iscritto a entrambi, chi solo al primo e il numero totale di persone diverse.

    ??? question "Soluzione"
        ```python
        primo = ["Lia", "Ugo", "Rita", "Teo"]
        secondo = ["Ugo", "Sara", "Teo"]
        a = set(primo)
        b = set(secondo)
        print("Entrambi:", sorted(a & b))       # ['Teo', 'Ugo']
        print("Solo il primo:", sorted(a - b))  # ['Lia', 'Rita']
        print("Persone diverse:", len(a | b))   # 5
        ```

5. Perché `{[1, 2], [3, 4]}` dà errore, mentre `{(1, 2), (3, 4)}` funziona?

    ??? question "Soluzione"
        Gli elementi di un insieme devono essere immutabili. Le liste si possono modificare, le tuple no ([capitolo 22](22-tuple-e-comprehension.md)): un insieme di coppie si costruisce quindi con le tuple.

---

!!! note "Vedi anche"
    [Dizionari](27-dizionari.md) — associare a ogni chiave un valore.
