# Informatica

Appunti di fondamenti di informatica in ventinove capitoli: come un calcolatore rappresenta ed elabora i dati, e come si programma in Python, dalle prime istruzioni ai file e alle strutture dati. Ogni capitolo tratta un solo argomento, lo spiega con esempi di codice funzionanti e si chiude con esercizi risolti. L'ordine è quello in cui conviene studiare: ogni capitolo usa solo concetti dei capitoli precedenti, indicati all'inizio nel riquadro «Prerequisiti».

## Come leggere gli appunti

!!! tip "Da ricordare"
    Le regole, le definizioni e gli schemi da sapere a memoria.

!!! warning "Attenzione"
    Gli errori più comuni e i punti in cui è facile confondersi.

!!! info "Approfondimento"
    Dettagli più tecnici, collegamenti e curiosità. Si possono saltare a una prima lettura.

Gli esercizi hanno la soluzione nascosta: si apre con un clic, dopo averci provato. Il codice degli esempi è scritto per Python 3 ed è stato eseguito: conviene ricopiarlo e provarlo, cambiando i dati per vedere che cosa succede. Nel testo i numeri decimali sono scritti con la virgola, nel codice con il punto, come vuole Python.

---

## Come funziona un calcolatore

- [1. Calcolatori e programmi](01-calcolatori-e-programmi.md): che cosa succede durante un calcolo, hardware e software, bit e istruzioni macchina, linguaggi assembly e ad alto livello, compilatori e interpreti.
- [2. Numeri interi in binario](02-numeri-interi-in-binario.md): sistemi posizionali, basi 2, 8 e 16, conversioni, somma e sottrazione, overflow.
- [3. Numeri con segno](03-numeri-con-segno.md): modulo e segno, complemento a due, intervalli rappresentabili, overflow con segno.
- [4. Numeri reali in virgola mobile](04-numeri-reali-in-virgola-mobile.md): virgola fissa e mobile, standard IEEE 754, errori di arrotondamento, i float di Python.
- [5. Codifica dei caratteri](05-codifica-dei-caratteri.md): ASCII, Unicode, UTF-8, testo semplice e formattato, cenni su immagini e suoni.
- [6. Il processore e il ciclo di istruzione](06-processore-e-ciclo-di-istruzione.md): CPU, ALU, registri, unità di controllo, ciclo fetch-decode-execute, clock e prestazioni.
- [7. Memoria, bus e sistema operativo](07-memoria-bus-e-sistema-operativo.md): che cosa fa la memoria, gerarchia di memoria, bus, compiti del sistema operativo.

## Programmare in Python

- [8. Algoritmi e diagrammi di flusso](08-algoritmi-e-diagrammi-di-flusso.md): che cos'è un algoritmo, sequenza, scelta e ripetizione, diagrammi di flusso, pseudocodice, un problema risolto dall'inizio, casi di prova.
- [9. Il primo programma in Python](09-primo-programma-in-python.md): il linguaggio, dove si scrive ed esegue un programma, `print`, errori di sintassi, di esecuzione e logici.
- [10. Variabili e aritmetica](10-variabili-e-aritmetica.md): variabili e tipi, costanti, operatori, divisione intera e resto, funzioni matematiche, conversioni.
- [11. Stringhe](11-stringhe.md): indici e porzioni, immutabilità, metodi, sequenze di escape, codici dei caratteri.
- [12. Input e output formattato](12-input-e-output-formattato.md): `input`, conversione dei dati letti, f-string e specificatori di formato, tabelle allineate.
- [13. L'istruzione if](13-istruzione-if.md): `if` ed `else`, operatori di confronto, confronto di float e stringhe, decisioni annidate, `elif`.
- [14. Condizioni booleane e validazione](14-condizioni-booleane-e-validazione.md): il tipo `bool`, `and`, `or`, `not`, cortocircuito, leggi di De Morgan, analisi di stringhe, validazione dell'input.
- [15. Il ciclo while](15-ciclo-while.md): ripetere finché vale una condizione, tracciamento a mano, errori frequenti, `break` e `continue`, valori sentinella.
- [16. Il ciclo for e gli algoritmi con i cicli](16-ciclo-for-e-algoritmi-con-cicli.md): `range`, `enumerate`, somme, conteggi, massimo e minimo, cicli annidati, elaborazione di stringhe.
- [17. Numeri casuali e simulazioni](17-numeri-casuali-e-simulazioni.md): il modulo `random`, simulare esperimenti, metodo Monte Carlo.
- [18. Funzioni](18-funzioni.md): definire e chiamare funzioni, parametri, `return`, funzioni senza valore, la funzione `main`, collaudo.
- [19. Parametri, visibilità e moduli](19-parametri-visibilita-e-moduli.md): passaggio dei parametri, argomenti per nome e di default, ambito delle variabili, raffinamenti successivi, moduli.

## Strutture dati e file

- [20. Liste](20-liste.md): creare liste, indici, riferimenti e copie, metodi, ordinamento, porzioni.
- [21. Algoritmi sulle liste](21-algoritmi-sulle-liste.md): ricerca, rimozione di elementi, scambi, ordinamento per selezione, liste passate alle funzioni.
- [22. Tuple e comprehension](22-tuple-e-comprehension.md): tuple, assegnazione multipla, `zip`, list comprehension.
- [23. Tabelle](23-tabelle.md): liste di liste, righe e colonne, celle vicine, copie superficiali e profonde.
- [24. File di testo e CSV](24-file-di-testo-e-csv.md): aprire e chiudere file, codifica, leggere e scrivere, scomporre le righe, il modulo `csv`.
- [25. Eccezioni](25-eccezioni.md): leggere un traceback, `try` ed `except`, validare l'input, sollevare eccezioni con `raise`.
- [26. Insiemi](26-insiemi.md): `set`, appartenenza, unione, intersezione e differenza, quando usarli.
- [27. Dizionari](27-dizionari.md): chiavi e valori, scorrere un dizionario, contare, raggruppare, tabelle di conversione.
- [28. Scegliere il contenitore](28-scegliere-il-contenitore.md): strutture annidate, ordinare con `key` e `lambda`, come scegliere la struttura dati.
- [29. Esercizi di riepilogo](29-esercizi-di-riepilogo.md): problemi completi con file, strutture dati e ordinamenti, con soluzione.

## Prepararsi alla prova intermedia

- [La prova intermedia](prova-intermedia.md): com'è fatta la prova (teoria e bonus, punti, tempo), che cosa ripassare per ogni domanda, esercizi dello stesso tipo con soluzione.
