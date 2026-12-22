---
hide:
  - toc
---

# Novità

Le ultime cinque modifiche al sito, dalla più recente.

<!--
Per aggiungere una novità: scriverla qui sotto, in cima, con un titolo «## giorno mese anno · titolo».
Il sito mostra solo le prime cinque (vedi hooks/novita.py): le più vecchie spariscono da sole
e si possono cancellare anche da questo file.
-->

## 22 dicembre 2026 · Chimica ricontrollata da cima a fondo

- Tutti i capitoli di [chimica](chimica/index.md) riletti, con i conti e gli esercizi rifatti. Corretti alcuni punti di teoria: la scala delle [forze intermolecolari](chimica/17-forze-intermolecolari.md#6-una-scala-delle-forze), la [polarità](chimica/11-geometria-e-ibridazione.md#5-polarita-e-geometria) delle molecole con coppie solitarie, la [solubilità della CO₂](chimica/19-soluzioni-e-concentrazioni.md#5-i-gas-nei-liquidi-la-legge-di-henry), l'[entalpia di sublimazione](chimica/21-passaggi-di-stato-e-diagrammi-di-fase.md#2-le-entalpie-di-transizione) dell'acqua, lo smog e i PFAS.
- Corretti alcuni risultati numerici e un esercizio di [elettrolisi](chimica/30-elettrolisi.md#leggi-di-faraday); nuovo avviso sulla velocità a cui si riferisce la costante *k* nelle [leggi integrate](chimica/24-cinetica-chimica.md#5-concentrazione-e-tempo-le-leggi-integrate). Nelle [tabelle di dati](chimica/tabelle-dati.md#21-composti-inorganici) una nota segnala un valore anomalo per CS₂.
- Sistemati i passaggi numerati che in alcuni esempi non apparivano come elenco, e le figure e gli schemi in cui le scritte si sovrapponevano alle linee.

## 22 dicembre 2026 · Analisi ricontrollata da cima a fondo

- Analisi, tutti i 24 capitoli: definizioni, dimostrazioni, esempi ed esercizi riletti e ricalcolati. Corretti l'esempio sulla differenza di funzioni crescenti ([capitolo 6](analisi/06-funzioni.md#42-somme-di-funzioni-monotone)), il campione per l'ordine di infinitesimo ([capitolo 12](analisi/12-simboli-di-landau.md#51-ordine-rispetto-a-un-campione)) e le condizioni sulle regole di derivazione ([capitolo 13](analisi/13-derivata.md#4-regole-di-derivazione)).
- Ipotesi più precise in altri punti: punti di non derivabilità ([capitolo 13](analisi/13-derivata.md#52-classificazione)), flessi con le derivate successive ([capitolo 16](analisi/16-formula-di-taylor.md#6-classificare-i-punti-stazionari)), sostituzione nell'integrale definito ([capitolo 19](analisi/19-integrale-definito.md)), soluzioni costanti ([capitolo 22](analisi/22-equazioni-a-variabili-separabili.md)).
- Grafici ritoccati dove le etichette finivano sopra le curve, ed elenchi che prima non andavano a capo nei capitoli 9, 12, 14, 16 e 19.

## 22 dicembre 2026 · Informatica ricontrollata

- Informatica: riletti tutti i 29 capitoli e il Quiz, eseguito tutto il codice e rifatti i conti. Corretti alcuni errori, fra cui i dati elaborabili con un calcolatore più veloce ([capitolo 6](informatica/06-processore-e-ciclo-di-istruzione.md#42-lalgoritmo-conta-piu-del-processore)), il ciclo con i numeri decimali ([capitolo 4](informatica/04-numeri-reali-in-virgola-mobile.md#esercizi)) e la codifica predefinita dei file, che da Python 3.15 è UTF-8 ([capitolo 24](informatica/24-file-di-testo-e-csv.md#21-la-codifica)).
- Informatica, capitoli 3, 8, 10, 15 e 18: alcuni elenchi puntati e numerati comparivano come testo di seguito, ora si vedono come elenchi.

## 18 dicembre 2026 · Teoremi sui limiti passo per passo

- Analisi, [capitolo 10](analisi/10-limiti-di-funzioni.md#3-teoremi-sui-limiti): le dimostrazioni dei teoremi sui limiti (unicità, permanenza del segno, carabinieri, limitatezza locale, prodotto) sono riscritte con un'idea iniziale a parole, i passaggi numerati e il perché di ogni scelta di ε e δ. Un riquadro spiega le tre mosse che tornano in tutte le dimostrazioni.
- Nuove dimostrazioni per il confronto (anche con limiti infiniti), la somma, «infinitesima per limitata», il cambio di variabile (con un esempio che mostra perché serve l'ipotesi $g(x) \neq y_0$) e il collegamento fra limiti di funzioni e di successioni.
- La permanenza del segno usa come tolleranza la distanza di $l$ da 0 ($\varepsilon = |l|$), che rende il ragionamento più diretto; un riquadro spiega quando conviene la scelta $\varepsilon = |l|/2$ dei libri.

## 17 dicembre 2026 · Definizioni anche a parole

- Analisi, capitoli sulle [funzioni](analisi/06-funzioni.md#3-iniettivita-e-suriettivita) e su [composizione e inversa](analisi/07-composizione-e-inversa.md#2-funzione-inversa): accanto a ogni definizione scritta con i simboli logici c'è la stessa definizione detta a parole, con un esempio. Immagine, controimmagine, iniettività, suriettività e biiettività hanno anche una tabella riassuntiva e un disegno a frecce.
- Analisi, capitoli [4](analisi/04-estremo-superiore.md), [9](analisi/09-successioni.md#3-le-definizioni-di-limite), [10](analisi/10-limiti-di-funzioni.md#11-per-x-che-tende-a-un-punto-finito) e [11](analisi/11-continuita.md): le definizioni con ε, δ e i quantificatori (intervallo, insieme illimitato, limite, continuità) lette un pezzo alla volta.

## 17 dicembre 2026 · Dimostrazioni più chiare

- Analisi, [capitolo 5](analisi/05-valore-assoluto-e-disequazioni.md#12-disuguaglianza-triangolare): la disuguaglianza triangolare è dimostrata passo per passo, con il perché di ogni passaggio, le proprietà del valore assoluto che usa e una seconda dimostrazione con i quadrati.
- Analisi, capitoli 2, 3, 6, 9-17 e 19: tutte le dimostrazioni riscritte con i passaggi esplicitati, i casi separati e la motivazione di ogni passo. Nuove dimostrazioni per il criterio del rapporto, i limiti laterali delle funzioni monotone e il minimo delle funzioni che vanno all'infinito agli estremi.

## 17 dicembre 2026 · Equazioni del secondo ordine

- Analisi, [nuovo capitolo 24](analisi/24-equazioni-lineari-del-secondo-ordine.md): equazioni lineari del secondo ordine a coefficienti costanti. Principio di sovrapposizione, polinomio caratteristico nei tre casi, oscillatore armonico e oscillazioni smorzate, metodo di somiglianza con la risonanza (e una scorciatoia per i termini noti del tipo polinomio per esponenziale), problema di Cauchy, con grafici ed esercizi risolti.
- Analisi, [capitolo 21](analisi/21-equazioni-differenziali.md#12-dove-si-collocano): dove si collocano le equazioni differenziali fra gli altri tipi di equazioni, e la notazione usata in fisica.

## 15 dicembre 2026 · Correzioni e proposte

- In fondo a ogni pagina ci sono i pulsanti per segnalare un errore, proporre un'aggiunta o lasciare un parere: aprono un modulo su GitHub con la pagina già indicata.
- In alto a destra c'è il link alla repository, e su ogni pagina la matita per proporre direttamente una modifica al testo.

## 15 dicembre 2026 · Stato solido e chimica organica

- Chimica, [nuovo capitolo 31](chimica/31-chimica-organica.md): idrocarburi e loro reazioni, isomeria, composti aromatici, gruppi funzionali (alcoli, fenoli, eteri, aldeidi, chetoni, acidi carbossilici, esteri, ammine, ammidi) e polimeri, con esercizi risolti.
- Chimica, [capitolo 14](chimica/14-legame-metallico-e-solidi.md#7-reticolo-cristallino-e-cella-elementare) molto ampliato sullo stato solido: allotropia e polimorfismo, sistemi cristallini, spazio occupato nelle celle cubiche, strutture dei solidi ionici, crescita dei monocristalli, raggi X, indici di Miller e legge di Bragg, vetri metallici e quasicristalli.
- Nuova pagina [Tabelle di dati](chimica/tabelle-dati.md) con potenziali standard di riduzione ed entalpie di formazione.
- Chimica, [capitolo 31](chimica/31-chimica-organica.md#141-lesterificazione): schema grafico dell'esterificazione, con le parti che si staccano e il nuovo legame, e i passaggi per scrivere un estere e dargli il nome.

## 15 dicembre 2026 · Equazioni differenziali

- Tre nuovi capitoli in fondo ad Analisi: [introduzione alle equazioni differenziali](analisi/21-equazioni-differenziali.md) e problema di Cauchy, [equazioni a variabili separabili](analisi/22-equazioni-a-variabili-separabili.md) ed [equazioni lineari del primo ordine](analisi/23-equazioni-lineari-del-primo-ordine.md), con grafici, esempi svolti ed esercizi risolti.
- Analisi, [capitolo 20](analisi/20-integrali-impropri.md#4-criteri-di-convergenza): quando converge l'integrale di $\frac{1}{x^p|\ln x|^q}$ vicino a $0$, a $1$ e all'infinito.

## 8 dicembre 2026 · Formule sistemate

- Informatica: alcune formule nei riquadri «Da ricordare» comparivano come testo grezzo invece di essere disegnate. Corrette nei capitoli [2](informatica/02-numeri-interi-in-binario.md), [3](informatica/03-numeri-con-segno.md), [6](informatica/06-processore-e-ciclo-di-istruzione.md) e [14](informatica/14-condizioni-booleane-e-validazione.md).
- Ogni pubblicazione ora controlla tutte le pagine: se una formula non viene disegnata, il sito non viene aggiornato finché non è corretta.

## 7 dicembre 2026 · Quiz di informatica

- Nuova pagina [Quiz](informatica/quiz.md) in fondo a Informatica: domande su Python e sull'architettura, somme in complemento a due e in modulo e segno, programmi da completare o da rimettere in ordine, tutto con soluzione.
- Informatica, [capitolo 3](informatica/03-numeri-con-segno.md#somma-in-modulo-e-segno): spiegata la somma in modulo e segno, con esempi.
- Analisi, [capitolo 1](analisi/01-logica.md): esempio più chiaro della differenza fra «o» inclusiva ed esclusiva.

## 3 dicembre 2026 · Il sito è online

Gli appunti si leggono direttamente dal browser, senza scaricare nulla. Ogni modifica pubblicata aggiorna il sito da sola in un paio di minuti.

## 2 dicembre 2026 · Nuovo aspetto

- Tema scuro nero e oro e tema chiaro «carta», da scegliere con il pulsante in alto.
- Il sito non contatta più servizi esterni: font e formule sono serviti dal sito stesso, e non ci sono cookie.
- Informatica: capitoli 1, 8 e 9 riscritti con esempi nuovi.
