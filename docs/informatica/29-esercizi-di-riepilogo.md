# Esercizi di riepilogo

Questo capitolo raccoglie problemi completi, del tipo che si affronta in una prova pratica di programmazione: leggere uno o più file, scegliere una struttura dati adatta, elaborare, ordinare e stampare o scrivere un risultato ben formattato. Ogni problema riporta il testo, un esempio dei file e dell'uscita attesa, qualche indicazione su come impostarlo e una soluzione completa, da aprire solo dopo averci provato.

!!! note "Prerequisiti"
    [File di testo e CSV](24-file-di-testo-e-csv.md) · [Dizionari](27-dizionari.md) · [Scegliere il contenitore](28-scegliere-il-contenitore.md)

!!! tip "Come affrontare un problema di questo tipo"
    1. Leggere tutto il testo e annotare **ingressi** (quali file, che formato) e **uscite** (che cosa stampare o scrivere, in che ordine).
    2. Elencare le **domande** che il programma dovrà fare ai dati: da lì si sceglie la struttura ([capitolo 28](28-scegliere-il-contenitore.md)).
    3. Dividere il lavoro in funzioni: lettura, elaborazione, stampa.
    4. Provare il programma su un file piccolo, controllando a mano il risultato, e poi su casi limite (righe ripetute, valori a pari merito, file vuoto).

Salvo dove detto diversamente, si suppone che i file esistano e siano scritti correttamente.

---

## 1. Classifica di un torneo

Il file `partite.txt` contiene i risultati delle partite di un torneo, una per riga: squadra di casa, squadra ospite, gol della squadra di casa, gol della squadra ospite, separati da virgole.

```text
Aquile,Lupi,2,1
Orsi,Falchi,0,0
Lupi,Orsi,3,1
Falchi,Aquile,1,2
Aquile,Orsi,1,1
Lupi,Falchi,1,1
```

Ogni vittoria vale 3 punti, ogni pareggio 1, ogni sconfitta 0. Scrivere un programma che stampa la classifica con, per ogni squadra, partite giocate (G), gol fatti (GF), gol subiti (GS), differenza reti (DR) e punti (P). La classifica è ordinata per punti decrescenti; a parità di punti per differenza reti, poi per gol fatti, infine in ordine alfabetico.

```text
    squadra     G  GF  GS  DR   P
 1. Aquile      3   5   3  +2   7
 2. Lupi        3   5   4  +1   4
 3. Falchi      3   2   3  -1   2
 4. Orsi        3   2   4  -2   2
```

**Come impostarlo.** Le squadre non sono note in anticipo e ognuna si ritrova dal nome: un dizionario nome → scheda, dove la scheda è a sua volta un dizionario con i contatori. Ogni partita aggiorna **due** schede, quindi conviene una funzione che registra il risultato dal punto di vista di una squadra e chiamarla due volte, scambiando i gol. L'ordinamento a più criteri si fa con una chiave che restituisce una tupla, con il segno meno per i criteri decrescenti.

??? question "Soluzione"
    ```python
    FILE_PARTITE = "partite.txt"


    def nuova_squadra():
        return {"punti": 0, "giocate": 0, "fatti": 0, "subiti": 0}


    def registra(classifica, squadra, fatti, subiti):
        """Aggiorna la riga di una squadra con il risultato di una partita."""
        riga = classifica.setdefault(squadra, nuova_squadra())
        riga["giocate"] = riga["giocate"] + 1
        riga["fatti"] = riga["fatti"] + fatti
        riga["subiti"] = riga["subiti"] + subiti
        if fatti > subiti:
            riga["punti"] = riga["punti"] + 3
        elif fatti == subiti:
            riga["punti"] = riga["punti"] + 1


    def leggi_classifica(nome_file):
        classifica = {}
        with open(nome_file, encoding="utf-8") as f:
            for riga in f:
                casa, ospite, gol_casa, gol_ospite = riga.strip().split(",")
                gol_casa = int(gol_casa)
                gol_ospite = int(gol_ospite)
                registra(classifica, casa, gol_casa, gol_ospite)
                registra(classifica, ospite, gol_ospite, gol_casa)
        return classifica


    def criterio(voce):
        nome, riga = voce
        differenza = riga["fatti"] - riga["subiti"]
        return (-riga["punti"], -differenza, -riga["fatti"], nome)


    def main():
        classifica = leggi_classifica(FILE_PARTITE)
        ordinata = sorted(classifica.items(), key=criterio)
        print(f"{'':4}{'squadra':<10}{'G':>3}{'GF':>4}{'GS':>4}{'DR':>4}{'P':>4}")
        for posizione, (nome, riga) in enumerate(ordinata, start=1):
            differenza = riga["fatti"] - riga["subiti"]
            print(f"{posizione:>2}. {nome:<10}{riga['giocate']:>3}{riga['fatti']:>4}"
                  f"{riga['subiti']:>4}{differenza:>+4}{riga['punti']:>4}")


    main()
    ```
    `classifica.items()` produce coppie `(nome, scheda)`, e la funzione `criterio` riceve una di queste coppie. Lo specificatore `+4` stampa il segno anche per i numeri positivi.

---

## 2. Pioggia per stazione e per mese

Il file `pioggia.csv` raccoglie le misure di pioggia di alcune stazioni meteorologiche. La prima riga è un'intestazione; ogni riga successiva contiene data (nel formato `aaaa-mm-gg`), nome della stazione e millimetri di pioggia caduti in quel giorno, separati da punto e virgola. I giorni senza pioggia non compaiono.

```text
data;stazione;mm
2026-01-04;Colle;12.4
2026-01-04;Pianura;3.0
2026-01-19;Colle;8.2
2026-02-02;Pianura;15.6
2026-02-02;Colle;21.0
2026-02-27;Lago;4.4
2026-03-11;Lago;30.5
2026-03-11;Colle;18.3
2026-03-12;Pianura;9.9
2026-04-05;Lago;2.1
```

Il programma deve stampare:

1. per ogni stazione, in ordine alfabetico, il totale di pioggia e il giorno più piovoso;
2. un istogramma con la pioggia totale di ogni mese (sommando tutte le stazioni), una riga per mese in ordine di calendario, solo per i mesi con misure; la barra del mese più piovoso è lunga 40 caratteri `#`, le altre in proporzione.

```text
Colle        59.9 mm   giorno più piovoso: 2026-02-02 (21.0 mm)
Lago         37.0 mm   giorno più piovoso: 2026-03-11 (30.5 mm)
Pianura      28.5 mm   giorno più piovoso: 2026-02-02 (15.6 mm)

gen   23.6 ################
feb   41.0 ############################
mar   58.7 ########################################
apr    2.1 #
```

**Come impostarlo.** Servono due raggruppamenti diversi degli stessi dati, che si possono costruire nella stessa lettura: un dizionario stazione → lista di coppie `(data, mm)` e un dizionario mese → totale. Il mese si estrae dalla data con una porzione di stringa. Per l'istogramma serve prima il massimo, quindi si stampa solo dopo aver letto tutto il file. La lunghezza di ogni barra è `round(valore / massimo * 40)`.

??? question "Soluzione"
    ```python
    import csv

    FILE_DATI = "pioggia.csv"
    LARGHEZZA = 40
    MESI = ["gen", "feb", "mar", "apr", "mag", "giu",
            "lug", "ago", "set", "ott", "nov", "dic"]


    def leggi_dati(nome_file):
        """Restituisce (per_stazione, per_mese).
        per_stazione: stazione -> lista di (data, mm)
        per_mese: numero del mese (1-12) -> mm totali, sommati su tutte le stazioni"""
        per_stazione = {}
        per_mese = {}
        with open(nome_file, encoding="utf-8", newline="") as f:
            lettore = csv.reader(f, delimiter=";")
            next(lettore)                                  # intestazione
            for data, stazione, mm in lettore:
                mm = float(mm)
                per_stazione.setdefault(stazione, []).append((data, mm))
                mese = int(data[5:7])
                per_mese[mese] = per_mese.get(mese, 0) + mm
        return per_stazione, per_mese


    def stampa_stazioni(per_stazione):
        for stazione in sorted(per_stazione):
            misure = per_stazione[stazione]
            totale = sum(mm for data, mm in misure)
            data_max, mm_max = max(misure, key=lambda m: m[1])
            print(f"{stazione:<10}{totale:7.1f} mm   giorno più piovoso: {data_max} ({mm_max} mm)")


    def stampa_istogramma(per_mese):
        massimo = max(per_mese.values())
        for mese in range(1, 13):
            if mese in per_mese:
                barra = "#" * round(per_mese[mese] / massimo * LARGHEZZA)
                print(f"{MESI[mese - 1]} {per_mese[mese]:6.1f} {barra}")


    def main():
        per_stazione, per_mese = leggi_dati(FILE_DATI)
        stampa_stazioni(per_stazione)
        print()
        stampa_istogramma(per_mese)


    main()
    ```
    Il formato `aaaa-mm-gg` ha un vantaggio: le date scritte così si ordinano correttamente anche come semplici stringhe, perché l'anno viene prima del mese e il mese prima del giorno, tutti con un numero fisso di cifre.

---

## 3. Magazzino e ordini

Il file `magazzino.txt` descrive gli articoli di un magazzino: codice, descrizione, quantità disponibile e prezzo unitario, separati da punto e virgola.

```text
A10;Quaderno a righe;120;1.80
A11;Quaderno a quadretti;40;1.80
B20;Penna blu;300;0.90
C05;Zaino;6;34.50
C07;Astuccio;15;7.20
```

Il file `ordini.txt` contiene gli ordini dei clienti, nell'ordine in cui sono arrivati: cliente, codice dell'articolo, quantità.

```text
Cartoleria Riva;A10;50
Scuola Verdi;C05;4
Cartoleria Riva;B20;100
Libreria Sole;C05;5
Scuola Verdi;A11;40
Libreria Sole;Z99;3
Scuola Verdi;C07;10
```

Il programma deve elaborare gli ordini uno dopo l'altro. Un ordine si evade solo se l'articolo esiste ed è disponibile in quantità sufficiente; in quel caso la giacenza diminuisce. Per gli ordini non evasi si stampa il motivo. Alla fine:

- si stampa l'importo totale dovuto da ogni cliente, dal più alto al più basso (i clienti senza ordini evasi non compaiono);
- si scrive il file `riordino.txt` con codice, descrizione e quantità rimasta degli articoli scesi sotto le 10 unità, in ordine di codice.

```text
Ordine 4: Libreria Sole chiede 5 x C05, disponibili 2
Ordine 6: articolo Z99 inesistente

Scuola Verdi         282.00 €
Cartoleria Riva      180.00 €
```

Contenuto di `riordino.txt`:

```text
A11;Quaderno a quadretti;0
C05;Zaino;2
C07;Astuccio;5
```

**Come impostarlo.** Per ogni ordine bisogna trovare l'articolo dal codice: un dizionario codice → scheda. Le giacenze cambiano durante l'elaborazione, quindi si modifica direttamente la scheda nel dizionario. Gli importi per cliente sono un conteggio, con `get(cliente, 0)`. Attenzione all'ordine dei controlli: prima si verifica che il codice esista, poi la quantità, altrimenti `articoli[codice]` darebbe `KeyError`.

??? question "Soluzione"
    ```python
    FILE_MAGAZZINO = "magazzino.txt"
    FILE_ORDINI = "ordini.txt"
    FILE_RIORDINO = "riordino.txt"
    SOGLIA = 10


    def leggi_magazzino(nome_file):
        """codice -> {"descrizione": ..., "quantita": ..., "prezzo": ...}"""
        articoli = {}
        with open(nome_file, encoding="utf-8") as f:
            for riga in f:
                codice, descrizione, quantita, prezzo = riga.strip().split(";")
                articoli[codice] = {"descrizione": descrizione,
                                    "quantita": int(quantita),
                                    "prezzo": float(prezzo)}
        return articoli


    def evadi_ordini(nome_file, articoli):
        """Scala le giacenze e restituisce cliente -> importo totale.
        Stampa gli ordini che non si possono evadere."""
        importi = {}
        with open(nome_file, encoding="utf-8") as f:
            for numero, riga in enumerate(f, start=1):
                cliente, codice, richiesti = riga.strip().split(";")
                richiesti = int(richiesti)
                if codice not in articoli:
                    print(f"Ordine {numero}: articolo {codice} inesistente")
                elif articoli[codice]["quantita"] < richiesti:
                    print(f"Ordine {numero}: {cliente} chiede {richiesti} x {codice}, "
                          f"disponibili {articoli[codice]['quantita']}")
                else:
                    articoli[codice]["quantita"] = articoli[codice]["quantita"] - richiesti
                    spesa = richiesti * articoli[codice]["prezzo"]
                    importi[cliente] = importi.get(cliente, 0) + spesa
        return importi


    def scrivi_riordino(nome_file, articoli):
        with open(nome_file, "w", encoding="utf-8") as out:
            for codice in sorted(articoli):
                a = articoli[codice]
                if a["quantita"] < SOGLIA:
                    out.write(f"{codice};{a['descrizione']};{a['quantita']}\n")


    def main():
        articoli = leggi_magazzino(FILE_MAGAZZINO)
        importi = evadi_ordini(FILE_ORDINI, articoli)
        print()
        for cliente, totale in sorted(importi.items(), key=lambda c: c[1], reverse=True):
            print(f"{cliente:<18}{totale:9.2f} €")
        scrivi_riordino(FILE_RIORDINO, articoli)


    main()
    ```

---

## 4. Prenotazioni in sala

Il file `sala.txt` rappresenta la pianta di una piccola sala: ogni riga è una fila (la prima riga è la fila più vicina al palco), ogni carattere un posto, `.` se libero e `X` se occupato.

```text
XX..X...
.X..XX..
........
XXXX.XXX
```

Il file `richieste.txt` contiene, una per riga, le richieste di prenotazione: il cognome di chi prenota e il numero di posti, che devono essere **vicini**, cioè consecutivi nella stessa fila.

```text
Bassi 3
Conti 2
Ferri 6
Galli 9
Mori 1
```

Per ogni richiesta il programma assegna il primo blocco di posti liberi consecutivi abbastanza grande, cercando dalla prima fila e, nella fila, da sinistra; i posti assegnati vengono segnati con l'iniziale del cognome. Se non c'è spazio, la richiesta viene rifiutata. Il programma stampa l'esito di ogni richiesta (file e posti numerati da 1) e scrive la pianta aggiornata nel file `sala_aggiornata.txt`.

```text
Bassi: fila 1, posti 6-8
Conti: fila 1, posti 3-4
Ferri: fila 3, posti 1-6
Galli: nessun blocco di 9 posti vicini
Mori: fila 2, posto 1
```

Contenuto di `sala_aggiornata.txt`:

```text
XXCCXBBB
MX..XX..
FFFFFF..
XXXX.XXX
```

**Come impostarlo.** La sala è una tabella di caratteri ([capitolo 23](23-tabelle.md)): ogni riga del file diventa una lista con `list(riga)`, così i posti si possono modificare (le stringhe sono immutabili). La ricerca del blocco è lo schema dei valori consecutivi: un contatore che cresce sui posti liberi e si azzera su quelli occupati; quando raggiunge `n`, il blocco finisce nella posizione corrente e inizia `n - 1` posti prima. Per scrivere la pianta, `"".join(fila)` ritrasforma ogni riga in una stringa.

??? question "Soluzione"
    ```python
    FILE_SALA = "sala.txt"
    FILE_RICHIESTE = "richieste.txt"
    FILE_NUOVA_SALA = "sala_aggiornata.txt"
    LIBERO = "."


    def leggi_sala(nome_file):
        """Restituisce la sala come lista di righe, ogni riga una lista di caratteri."""
        sala = []
        with open(nome_file, encoding="utf-8") as f:
            for riga in f:
                riga = riga.strip()
                if riga != "":
                    sala.append(list(riga))
        return sala


    def cerca_posti(sala, n):
        """Restituisce (fila, primo_posto) del primo blocco di n posti liberi
        consecutivi, cercando dalla prima fila e da sinistra; None se non c'è."""
        for i in range(len(sala)):
            consecutivi = 0
            for j in range(len(sala[i])):
                if sala[i][j] == LIBERO:
                    consecutivi = consecutivi + 1
                    if consecutivi == n:
                        return i, j - n + 1
                else:
                    consecutivi = 0
        return None


    def main():
        sala = leggi_sala(FILE_SALA)
        with open(FILE_RICHIESTE, encoding="utf-8") as f:
            for riga in f:
                nome, n = riga.split()
                n = int(n)
                trovato = cerca_posti(sala, n)
                if trovato is None:
                    print(f"{nome}: nessun blocco di {n} posti vicini")
                else:
                    i, j = trovato
                    for k in range(j, j + n):
                        sala[i][k] = nome[0]
                    if n == 1:
                        print(f"{nome}: fila {i + 1}, posto {j + 1}")
                    else:
                        print(f"{nome}: fila {i + 1}, posti {j + 1}-{j + n}")

        with open(FILE_NUOVA_SALA, "w", encoding="utf-8") as out:
            for fila in sala:
                out.write("".join(fila) + "\n")


    main()
    ```
    `cerca_posti` restituisce una tupla oppure `None`; il confronto `is None` è il modo usuale di controllare quel caso.

---

## 5. Famiglie di anagrammi

Due parole sono **anagrammi** se usano le stesse lettere lo stesso numero di volte, in un ordine diverso: «lago» e «gola». Il file `parole.txt` contiene una parola per riga, con maiuscole e minuscole mescolate e qualche ripetizione.

```text
Roma
teatro
lago
ventola
amor
pane
calendario
mora
attore
gola
volante
ramo
silenzio
locandiera
orma
rame
mare
```

Scrivere un programma che stampa le famiglie di anagrammi presenti nel file, cioè i gruppi di almeno due parole che sono anagrammi fra loro. Le parole vanno considerate in minuscolo e contate una sola volta. Ogni famiglia si stampa con il numero di parole e le parole in ordine alfabetico; le famiglie più numerose vengono prima e, a parità, si segue l'ordine alfabetico della prima parola.

```text
5: amor, mora, orma, ramo, roma
2: attore, teatro
2: calendario, locandiera
2: gola, lago
2: mare, rame
2: ventola, volante
```

**Come impostarlo.** Il punto chiave è trovare un valore che sia **uguale per tutti gli anagrammi** e diverso per parole che non lo sono: le lettere della parola messe in ordine alfabetico («lago» e «gola» diventano entrambe «aglo»). Con questa «firma» come chiave, un dizionario firma → lista di parole raggruppa automaticamente ogni famiglia. Un insieme ricorda le parole già viste, per scartare le ripetizioni.

??? question "Soluzione"
    ```python
    FILE_PAROLE = "parole.txt"


    def firma(parola):
        """Le lettere della parola in ordine alfabetico: è uguale per tutti gli anagrammi."""
        return "".join(sorted(parola.lower()))


    def main():
        famiglie = {}
        viste = set()
        with open(FILE_PAROLE, encoding="utf-8") as f:
            for riga in f:
                parola = riga.strip().lower()
                if parola != "" and parola not in viste:
                    viste.add(parola)
                    famiglie.setdefault(firma(parola), []).append(parola)

        gruppi = [sorted(g) for g in famiglie.values() if len(g) >= 2]
        gruppi.sort(key=lambda g: (-len(g), g[0]))
        for g in gruppi:
            print(f"{len(g)}: {', '.join(g)}")


    main()
    ```
    Confrontare ogni parola con tutte le altre funzionerebbe, ma con $n$ parole richiede circa $n^2/2$ confronti; con la firma ogni parola si elabora una volta sola, e il programma resta veloce anche con un vocabolario di centomila parole.

---

## Altri problemi per esercitarsi

Senza soluzione, per mettersi alla prova. Per ciascuno conviene prima scrivere quali domande si faranno ai dati e scegliere la struttura di conseguenza.

1. **Registro presenze.** Un file contiene righe `data;nome` con le presenze di un gruppo di persone a una serie di incontri. Stampare, per ogni persona, il numero di presenze e la percentuale sul totale degli incontri (il numero di date diverse nel file), ordinando dalla persona più assidua; elencare poi le date in cui erano presenti tutti.
2. **Consumi di un'auto.** Un file registra i rifornimenti: data, chilometri segnati dal contachilometri, litri. Calcolare il consumo (km/l) fra ogni rifornimento e il successivo, il consumo medio e il tratto con il consumo peggiore. Segnalare le righe in cui i chilometri non sono crescenti.
3. **Turni di lavoro.** Un file CSV contiene `persona,giorno,ora_inizio,ora_fine` con orari nel formato `hh:mm`. Calcolare le ore lavorate da ogni persona nella settimana e scrivere su un file chi supera le 40 ore. Segnalare le persone che hanno due turni sovrapposti nello stesso giorno.
4. **Mappa del tesoro.** Un file contiene una griglia di caratteri (`.` terreno, `#` roccia, `T` tesoro) e un secondo file una sequenza di mosse (`N`, `S`, `E`, `O`) a partire dall'angolo in alto a sinistra. Una mossa verso una roccia o fuori dalla mappa viene ignorata. Stampare quanti tesori sono stati raccolti, la posizione finale e la mappa con il percorso segnato.

---

!!! note "Vedi anche"
    [Indice di Informatica](index.md) — l'elenco completo dei capitoli.
