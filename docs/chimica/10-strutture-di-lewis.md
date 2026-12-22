# Strutture di Lewis

Una **struttura di Lewis** è il modo più semplice per rappresentare come gli atomi di una molecola o di uno ione poliatomico sono legati: mostra quali atomi sono uniti, con quanti legami, e dove stanno gli elettroni di valenza che non partecipano ai legami. È un modello volutamente semplificato, che non dice nulla sui livelli energetici degli elettroni, ma per gli elementi leggeri funziona molto bene ed è il punto di partenza per prevedere la forma delle molecole.

!!! note "Prerequisiti"
    - [Legame ionico e covalente](../chimica/09-legame-ionico-e-covalente.md): che cos'è un legame covalente, elettronegatività.
    - [Nomenclatura](../chimica/01-nomenclatura.md): ossiacidi e loro anioni.

---

## 1. Elettroni di valenza e regola dell'ottetto

Nella **notazione di Lewis** un elemento si scrive con il suo simbolo circondato da tanti punti quanti sono i suoi **elettroni di valenza**, quelli del guscio più esterno: sono gli unici che partecipano ai legami. Per gli elementi dei blocchi s e p il loro numero si legge dal gruppo.

| Gruppo | 1 | 2 | 13 | 14 | 15 | 16 | 17 | 18 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Elettroni di valenza | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| Legami covalenti tipici | 1 | 2 | 3 | 4 | 3 | 2 | 1 | 0 |

!!! tip "Da ricordare: la regola dell'ottetto"
    Gli atomi tendono a formare legami fino ad avere intorno a sé **otto elettroni** di valenza, la configurazione di un gas nobile. L'idrogeno si ferma a **due**, come l'elio.

Un legame covalente è una **coppia di elettroni condivisa**, e si disegna con un trattino. Le coppie che restano su un solo atomo si chiamano **coppie solitarie** (o coppie di non legame) e si disegnano come due punti.

!!! warning "Attenzione: come si contano gli elettroni per l'ottetto"
    Per verificare l'ottetto, ogni coppia condivisa si conta **per intero su entrambi** gli atomi che la condividono: un legame vale 2 elettroni per ciascuno dei due atomi. Nel calcolo della carica formale (sezione 5) invece la coppia si divide a metà. Sono due conteggi con scopi diversi.

### 1.1 Contare gli elettroni di valenza con i gusci

Per gli elementi leggeri si può ricavare il numero di elettroni di valenza anche da $Z$, senza la tavola, con uno schema semplificato a gusci: 2 elettroni nel primo guscio, 8 nel secondo, 8 nel terzo. Il fosforo (Z = 15) ha quindi 2 + 8 + 5: cinque elettroni di valenza. Lo schema funziona per i primi venti elementi circa; dal quarto periodo entrano in gioco gli orbitali d, e serve la [configurazione elettronica](../chimica/07-configurazione-elettronica.md) completa.

---

## 2. Le strutture più semplici

Nelle figure di questo capitolo un trattino è una coppia di legame, `··` sopra o sotto un atomo e `:` di fianco sono una coppia solitaria.

**Acqua.** L'ossigeno ha 6 elettroni di valenza: due formano i legami con gli idrogeni, quattro restano su di lui come due coppie solitarie.

```
   ··
H – O – H
   ··
```

**Ammoniaca.** L'azoto ha 5 elettroni di valenza: tre legami con gli idrogeni, una coppia solitaria.

```
    ··
H – N – H
    |
    H
```

**Legami multipli.** Se per completare gli ottetti non bastano i legami singoli, due atomi possono condividere due coppie (**legame doppio**) o tre (**legame triplo**).

```
··      ··                    ··  ··
O = C = O       :N ≡ N:       O = O
··      ··                    ··  ··
```

Nel diossido di carbonio ogni ossigeno ha due coppie solitarie e il carbonio nessuna; nell'azoto ogni atomo ha una coppia solitaria; nell'ossigeno molecolare ogni atomo ne ha due.

!!! tip "Da ricordare: legami polari non vuol dire molecola polare"
    CO₂ e H₂O hanno entrambe legami polari, ma solo l'acqua è una molecola polare. CO₂ è lineare e i due dipoli opposti si annullano; l'acqua è piegata, perché le coppie solitarie dell'ossigeno respingono le coppie di legame, e i due dipoli si sommano. Decide la geometria, che si studia con il modello VSEPR in [Geometria e ibridazione](../chimica/11-geometria-e-ibridazione.md).

---

## 3. La procedura in cinque passi

1. **Contare gli elettroni di valenza** di tutti gli atomi, tenendo conto della carica: si aggiunge un elettrone per ogni carica negativa, se ne toglie uno per ogni carica positiva.
2. **Scrivere lo scheletro**, con gli atomi nell'ordine in cui sono legati e un legame singolo fra ogni coppia di atomi legati:
    - l'atomo centrale è di solito il **meno elettronegativo** (mai il fluoro, quasi mai l'ossigeno);
    - gli atomi di **idrogeno sono sempre terminali**;
    - negli ossiacidi gli idrogeni sono legati agli ossigeni, non all'atomo centrale;
    - molecole e ioni hanno in genere strutture compatte e simmetriche.
3. **Completare gli ottetti** degli atomi terminali con coppie solitarie.
4. **Mettere gli elettroni rimasti sull'atomo centrale**, anche superando l'ottetto se l'atomo è del terzo periodo o oltre.
5. **Se l'atomo centrale non ha l'ottetto**, trasformare coppie solitarie degli atomi vicini in legami doppi o tripli.

!!! tip "Da ricordare: il controllo finale"
    Tutti gli elettroni di valenza contati al passo 1 devono comparire nella struttura, né uno di più né uno di meno. In una struttura completa, salvo i radicali (sezione 7.1), non restano elettroni spaiati.

### Esempio svolto

**Testo.** Scrivi la struttura di Lewis della formaldeide, CH₂O.

**Svolgimento.**

1. Elettroni di valenza: C 4 + 2 × H 1 + O 6 = 12.
2. Scheletro: il carbonio è centrale (meno elettronegativo dell'ossigeno, e gli idrogeni sono terminali). Tre legami singoli, C–H, C–H, C–O: 6 elettroni usati, ne restano 6.
3. I 6 elettroni rimasti vanno sull'ossigeno come tre coppie solitarie: l'ossigeno ha l'ottetto. Ne restano 0.
4. Non ci sono elettroni da mettere sul carbonio, che ha solo 6 elettroni intorno (tre legami).
5. Una coppia solitaria dell'ossigeno diventa un secondo legame C–O.

**Risultato.**

```
H
  \     ··
   C = O
  /     ··
H
```

Carbonio con quattro legami (8 elettroni), ossigeno con un doppio legame e due coppie solitarie (8 elettroni), 12 elettroni in tutto.

### Esempio svolto

**Testo.** Scrivi la struttura di Lewis del perossido di idrogeno, H₂O₂.

**Svolgimento.**

1. Elettroni di valenza: 2 × 1 + 2 × 6 = 14.
2. Scheletro: gli idrogeni sono terminali, quindi H–O–O–H. Tre legami singoli, 6 elettroni; ne restano 8.
3. Due coppie solitarie su ciascun ossigeno: 8 elettroni. Ne restano 0, e ogni ossigeno ha l'ottetto (due legami e due coppie).

**Risultato.**

```
    ··   ··
H – O – O – H
    ··   ··
```

---

## 4. Il legame dativo

Nel **legame dativo** (o **di coordinazione**) entrambi gli elettroni della coppia condivisa provengono dallo stesso atomo. Una volta formato, è del tutto indistinguibile da un legame covalente ordinario: la differenza riguarda l'origine degli elettroni, non il legame che ne risulta.

L'esempio più semplice è lo ione ammonio. L'ammoniaca ha una coppia solitaria sull'azoto; lo ione H⁺ non ha elettroni. L'azoto mette a disposizione la sua coppia e si forma un quarto legame N–H:

NH₃ + H⁺ → NH₄⁺

Nello ione ammonio i quattro legami N–H sono identici: non c'è modo di dire quale fosse quello dativo. Allo stesso modo l'acqua lega un H⁺ formando lo ione ossonio H₃O⁺.

Anche nell'acido nitrico si può descrivere un legame dativo. L'azoto ha cinque elettroni di valenza: uno serve per il legame singolo con l'ossigeno che porta l'idrogeno, due per il doppio legame con un secondo ossigeno; gli ultimi due, la coppia solitaria, sono donati al terzo ossigeno in un legame dativo. Così l'azoto impiega tutti e cinque i suoi elettroni. La sezione 5 mostra lo stesso legame descritto con le cariche formali.

---

## 5. La carica formale

!!! tip "Da ricordare: la definizione"
    La **carica formale** di un atomo è la carica che avrebbe se tutte le coppie di legame fossero condivise in parti uguali fra i due atomi, come se avessero la stessa elettronegatività:

    $$
    CF = (\text{elettroni di valenza}) - (\text{elettroni non condivisi}) - \tfrac12\,(\text{elettroni di legame})
    $$

Si assegnano all'atomo tutti i suoi elettroni non condivisi e metà di quelli di ogni suo legame, singolo, doppio o triplo che sia; se ne ha più di quanti ne avrebbe da neutro, la carica formale è negativa, se ne ha meno è positiva.

!!! tip "Da ricordare: il controllo"
    La **somma delle cariche formali** è uguale alla carica complessiva: zero per una molecola, la carica dello ione per uno ione.

La notazione CN⁻ mette la carica in alto a destra, come bilancio complessivo; la struttura di Lewis dice invece su quale atomo si trova. Le due informazioni non si contraddicono.

### 5.1 Da dove viene la carica di un anione

Quando un acido si dissocia in acqua, lo ione H⁺ se ne va **senza il suo elettrone**: l'elettrone che l'idrogeno condivideva resta sull'atomo a cui era legato. È da lì che nasce la carica negativa dell'anione, ed è così che si capisce su quale atomo collocarla. Nell'acido ipocloroso H–O–Cl, per esempio, l'idrogeno è legato all'ossigeno: nello ione ipoclorito ClO⁻ la carica negativa sta sull'ossigeno, che ha ora tre coppie solitarie e un solo legame, $CF = 6 - 6 - 1 = -1$.

Lo stesso ragionamento serve a scrivere la formula di un sale: si parte dall'acido, si tolgono gli H⁺ e si mettono al loro posto i cationi (vedi [Nomenclatura](../chimica/01-nomenclatura.md)).

### 5.2 Scegliere fra strutture diverse

Spesso per la stessa specie si possono scrivere più strutture di Lewis, tutte con gli ottetti completi. La carica formale serve a scegliere la più importante.

!!! tip "Da ricordare: i criteri di scelta"
    1. Si preferisce la struttura con le cariche formali **più vicine a zero**, cioè con il maggior numero di elettroni impegnati in legami covalenti e il minor numero di cariche separate.
    2. Se restano cariche, quelle **negative** devono stare sugli atomi **più elettronegativi**.

### Esempio svolto

**Testo.** Per lo ione cianato OCN⁻ (carbonio centrale) si possono scrivere tre strutture con l'ottetto. Calcola le cariche formali e scegli la più importante.

**Svolgimento.**

1. Elettroni di valenza: O 6 + C 4 + N 5 + 1 (carica) = 16.
2. Le tre strutture differiscono per la distribuzione dei legami intorno al carbonio, che ha sempre quattro legami e nessuna coppia solitaria ($CF_\text{C} = 4 - 0 - 4 = 0$ in tutte):

    | Struttura | Ossigeno | Azoto | Cariche formali O, C, N |
    | --- | --- | --- | --- |
    | (a) O=C=N | doppio legame, 2 coppie: $6 - 4 - 2 = 0$ | doppio legame, 2 coppie: $5 - 4 - 2 = -1$ | 0, 0, −1 |
    | (b) O–C≡N | singolo, 3 coppie: $6 - 6 - 1 = -1$ | triplo, 1 coppia: $5 - 2 - 3 = 0$ | −1, 0, 0 |
    | (c) O≡C–N | triplo, 1 coppia: $6 - 2 - 3 = +1$ | singolo, 3 coppie: $5 - 6 - 1 = -2$ | +1, 0, −2 |

3. In tutte la somma è −1, la carica dello ione.
4. La (c) separa più cariche e mette una carica positiva sull'ossigeno: si scarta. Fra (a) e (b), entrambe con una sola carica −1, si preferisce quella con la carica sull'atomo più elettronegativo, l'ossigeno.

**Risultato.** La struttura più importante è la (b), ⁻O–C≡N, seguita dalla (a); la (c) contribuisce pochissimo.

### 5.3 Strutture con separazione di carica

Prendiamo lo ione fosfato, PO₄³⁻, che deriva dall'acido fosforico H₃PO₄ per perdita dei tre H⁺. Si possono scrivere due tipi di struttura.

| Struttura | Legami del fosforo | Cariche formali |
| --- | --- | --- |
| Con un doppio legame P=O | un P=O e tre P–O | P 0; tre O singoli −1 ciascuno; O doppio 0. Totale −3. |
| Con soli legami singoli | quattro P–O | P +1; quattro O −1 ciascuno. Totale −3. |

Nella seconda il doppietto del doppio legame è stato lasciato tutto all'ossigeno: quello che era un legame covalente diventa un'attrazione fra una carica positiva sul fosforo e una negativa sull'ossigeno. Non è una struttura sbagliata, è una struttura limite legittima, ma secondo il primo criterio si preferisce la prima, che ha meno cariche separate. In entrambe le cariche negative stanno sugli ossigeni, più elettronegativi del fosforo: metterle sul fosforo, con una carica positiva su un ossigeno, sarebbe sbagliato.

---

## 6. La risonanza

Talvolta per una stessa specie si possono scrivere più strutture di Lewis **equivalenti**, che differiscono solo per la disposizione degli elettroni, non per la posizione degli atomi. Si chiamano **strutture limite** (o di risonanza), e si collegano con una freccia a doppia punta ⟷.

!!! tip "Da ricordare: l'ibrido di risonanza"
    La struttura reale non è nessuna delle strutture limite, ma un **ibrido di risonanza** intermedio fra tutte. Gli elettroni dei legami multipli non sono fissati fra due atomi: sono **delocalizzati** sull'intera struttura.

### Esempio svolto

**Testo.** Scrivi le strutture di risonanza dello ione nitrito, NO₂⁻, e ricava l'ordine di legame N–O.

**Svolgimento.**

1. Elettroni di valenza: N 5 + 2 × O 6 + 1 = 18.
2. Scheletro O–N–O: 4 elettroni. Completando gli ottetti degli ossigeni (3 coppie ciascuno) se ne usano altri 12; ne restano 2, che vanno sull'azoto come coppia solitaria.
3. L'azoto ha solo 6 elettroni: una coppia solitaria di un ossigeno diventa un doppio legame N=O.
4. Il doppio legame può stare sull'uno o sull'altro ossigeno, che sono equivalenti: due strutture limite.

    ```
    ··  ··  ··           ··  ··  ··
    O = N – O:⁻    ⟷   ⁻:O – N = O
    ··      ··           ··      ··
    ```

5. Nell'ibrido ogni legame N–O è «a metà» fra singolo e doppio: tre coppie di legame distribuite su due legami.

**Risultato.** Due strutture limite equivalenti, ordine di legame $3/2 = 1{,}5$; la carica negativa è distribuita sui due ossigeni.

### 6.1 Le prove sperimentali

Se una delle strutture limite fosse quella reale, i legami dovrebbero essere diversi, uno singolo e uno doppio. Le misure dicono il contrario.

- Nell'**ozono**, O₃, i due legami O–O sono lunghi entrambi 128 pm, a metà fra un legame singolo O–O (148 pm) e uno doppio O=O (121 pm). L'ozono e l'ossigeno O₂ sono **allotropi**: forme diverse dello stesso elemento nello stesso stato fisico.
- Nello **ione nitrato**, NO₃⁻, i tre legami N–O sono identici. Nell'acido nitrico HNO₃ uno dei tre ossigeni porta l'idrogeno ed è diverso dagli altri due: il doppio legame può stare su uno dei due equivalenti, e le strutture limite sono **due**. Perso l'idrogeno, nello ione i tre ossigeni diventano equivalenti e le strutture limite sono **tre**: ordine di legame $4/3 \approx 1{,}33$.

!!! warning "Attenzione: che cosa non è la risonanza"
    - Le molecole **non oscillano** da una struttura limite all'altra, e in un campione non ci sono metà molecole in una forma e metà nell'altra: tutte hanno la stessa struttura, quella intermedia.
    - Le strutture limite differiscono **solo per gli elettroni**, mai per la posizione dei nuclei: la geometria della molecola è una sola.
    - La freccia di risonanza ⟷ non va confusa con la doppia freccia ⇌ dell'[equilibrio chimico](../chimica/23-equilibrio-chimico.md), che collega specie diverse e realmente interconvertibili.

---

## 7. Le eccezioni alla regola dell'ottetto

### 7.1 Radicali: un numero dispari di elettroni

Se il numero totale di elettroni di valenza è dispari, l'ottetto per tutti gli atomi è aritmeticamente impossibile: almeno un elettrone resta spaiato. Le specie con elettroni spaiati si chiamano **radicali**. Esempi: il monossido di azoto NO (5 + 6 = 11 elettroni), il diossido di azoto NO₂ (17), il radicale metile ·CH₃ (7). I radicali sono in genere molto reattivi; NO₂, per esempio, tende a unirsi a un'altra molecola uguale formando N₂O₄. Una specie con due elettroni spaiati si chiama biradicale.

### 7.2 Ottetto incompleto

Boro e alluminio hanno tre elettroni di valenza e possono formare tre legami: nel trifluoruro di boro BF₃ i fluori completano l'ottetto, ma il **boro si ferma a sei elettroni**. Per questo BF₃ accetta volentieri una coppia di elettroni da una molecola che ne ha una solitaria, come l'ammoniaca, formando un legame dativo: BF₃ + NH₃ → F₃B–NH₃.

### 7.3 Ottetto espanso

Gli atomi dal **terzo periodo in poi** possono avere intorno più di otto elettroni.

- Il pentacloruro di fosforo, PCl₅: il fosforo usa tutti e cinque i suoi elettroni di valenza per cinque legami con altrettanti cloro, e ha 10 elettroni intorno.
- L'esafluoruro di zolfo, SF₆: sei legami, 12 elettroni intorno allo zolfo.
- Il fosforo forma sia PCl₃ (ottetto) sia PCl₅ (ottetto espanso): è la **covalenza variabile**.

!!! tip "Da ricordare: perché PCl₅ sì e NCl₅ no"
    Azoto e fosforo hanno entrambi 5 elettroni di valenza, ma solo il fosforo forma un pentacloruro. Gli elementi del secondo periodo (C, N, O, F) **non superano mai l'ottetto**. Quelli dal terzo periodo in poi possono farlo perché sono abbastanza **grandi** da ospitare cinque o sei atomi intorno a sé, e perché hanno orbitali d vuoti non troppo lontani in energia. Per lo stesso motivo esiste SF₆ ma non OF₆.

Quando si scrivono gli ossoanioni del terzo periodo, l'ottetto espanso permette di ridurre le cariche formali. Per lo ione solfato SO₄²⁻ (32 elettroni di valenza):

| Struttura | Legami dello zolfo | Cariche formali |
| --- | --- | --- |
| Solo ottetto | quattro S–O | S +2; quattro O −1 ciascuno |
| Ottetto espanso | due S=O e due S–O | S 0; due O −1, due O 0 |

Secondo i criteri della sezione 5.2 si preferisce la seconda, ed è la struttura che si trova di solito nei testi di chimica generale. Le stesse considerazioni valgono per H₂SO₄ e H₃PO₄.

!!! info "Approfondimento: quanto contano davvero gli orbitali d"
    I calcoli di chimica quantistica mostrano che il contributo degli orbitali d dello zolfo e del fosforo ai legami è piccolo, e che una descrizione più fedele del solfato è più vicina alla struttura con quattro legami singoli e cariche separate, rese meno estreme dalla polarità dei legami S–O. La struttura con i doppi legami resta comunque una rappresentazione comoda e molto usata, purché la si prenda per quello che è: un modo di contare gli elettroni.

---

## 8. Le strutture di Lewis dei composti ionici

Anche per i composti ionici si può scrivere una struttura di Lewis, ma non ci sono coppie condivise: c'è **trasferimento** di elettroni. Nell'ossido di sodio, Na₂O, ognuno dei due atomi di sodio cede il suo unico elettrone di valenza all'ossigeno:

```
            ··   2−
2 Na⁺    [ :O: ]
            ··
```

- Il catione si scrive **senza elettroni**, con la sua carica: li ha ceduti tutti.
- L'anione si scrive con l'**ottetto completo fra parentesi quadre** e la carica fuori.
- I coefficienti bilanciano le cariche: due Na⁺ per ogni O²⁻.

È la differenza fra legame ionico e covalente resa visiva.

---

## 9. I limiti del modello di Lewis

Il modello di Lewis non si chiede **dove** si trovino gli elettroni, cioè in quali livelli energetici: tratta tutti gli elettroni di valenza come ugualmente disponibili a formare legami. Per questo:

- funziona bene per gli elementi leggeri, in pratica i primi due o tre periodi;
- non spiega la geometria delle molecole, né perché gli elettroni si appaino;
- non spiega alcune proprietà, come il paramagnetismo dell'ossigeno O₂, che ha due elettroni spaiati nonostante la struttura di Lewis non ne mostri nessuno (vedi [Orbitali molecolari e bande](../chimica/13-orbitali-molecolari-e-bande.md)).

Dire che gli elettroni stanno «intorno a un atomo» è solo un modo per contarli sulla carta, non una descrizione di come si muovono. Per capire la forma delle molecole e la natura dei legami serve sapere dove sono gli elettroni: è quello che fanno il modello VSEPR, l'ibridazione e la teoria degli orbitali molecolari.

---

## Esercizi

### Contare gli elettroni

1. Quanti elettroni di valenza totali hanno NH₃, CO₃²⁻ e SF₆?

    ??? question "Soluzione"
        NH₃: 5 + 3 = 8. CO₃²⁻: 4 + 18 + 2 (carica) = 24. SF₆: 6 + 42 = 48.

2. Qual è la differenza fra come si contano gli elettroni per verificare l'ottetto e come si contano per la carica formale?

    ??? question "Soluzione"
        Per l'ottetto ogni coppia condivisa conta 2 elettroni su entrambi gli atomi; per la carica formale conta 1 per atomo, cioè si divide a metà.

### Scrivere le strutture

1. Scrivi la struttura di Lewis dell'acido cianidrico HCN.

    ??? question "Soluzione"
        10 elettroni di valenza. Scheletro H–C–N (l'idrogeno è terminale, il carbonio è meno elettronegativo dell'azoto). Per dare l'ottetto al carbonio servono un triplo legame C≡N e una coppia solitaria sull'azoto: H–C≡N:. Tutte le cariche formali sono zero.

2. Scrivi la struttura di Lewis del metanolo, CH₃OH, e indica quante coppie solitarie ha.

    ??? question "Soluzione"
        14 elettroni. Il carbonio è legato a tre idrogeni e all'ossigeno, l'ossigeno all'idrogeno rimanente: cinque legami singoli (10 elettroni) e due coppie solitarie sull'ossigeno (4 elettroni). Due coppie solitarie in tutto.

3. Scrivi la struttura di Lewis dello ione ipoclorito ClO⁻ e indica le cariche formali.

    ??? question "Soluzione"
        7 + 6 + 1 = 14 elettroni. Cl–O con tre coppie solitarie su ciascun atomo. CF(Cl) = 7 − 6 − 1 = 0, CF(O) = 6 − 6 − 1 = −1: la carica sta sull'ossigeno, più elettronegativo.

4. Il monossido di azoto NO ha 11 elettroni di valenza. Che cosa implica per la sua struttura di Lewis?

    ??? question "Soluzione"
        Con un numero dispari di elettroni l'ottetto per tutti gli atomi è impossibile: almeno un elettrone resta spaiato. NO è un radicale.

### Carica formale e risonanza

1. Calcola la carica formale dell'azoto nello ione ammonio NH₄⁺.

    ??? question "Soluzione"
        L'azoto ha 0 elettroni non condivisi e 4 legami: $CF = 5 - 0 - 4 = +1$, che è la carica dello ione.

2. Calcola la carica formale di uno dei tre ossigeni dello ione fosfato che nell'acido portavano un idrogeno.

    ??? question "Soluzione"
        6 elettroni non condivisi e un legame singolo: $CF = 6 - 6 - 1 = -1$.

3. Fra due strutture limite di uno stesso ione, quale si preferisce e in base a quali criteri?

    ??? question "Soluzione"
        Quella con le cariche formali più vicine a zero (più legami covalenti, meno cariche separate); a parità, quella con le cariche negative sugli atomi più elettronegativi.

4. Quante strutture di risonanza equivalenti ha lo ione carbonato? Qual è l'ordine di legame C–O?

    ??? question "Soluzione"
        Tre, perché i tre ossigeni sono equivalenti; ordine di legame $4/3 \approx 1{,}33$.

5. Nello ione nitrato quante strutture di risonanza equivalenti ci sono? E nell'acido nitrico?

    ??? question "Soluzione"
        Tre nello ione, perché i tre ossigeni sono equivalenti. Due nell'acido, perché uno dei tre ossigeni porta l'idrogeno ed è diverso.

6. Scrivi le strutture di risonanza del diossido di zolfo SO₂ rispettando l'ottetto, e calcola le cariche formali.

    ??? question "Soluzione"
        18 elettroni. Con l'ottetto: O=S–O, con una coppia solitaria sullo zolfo. CF: O doppio 0, S +1, O singolo −1. Il doppio legame può stare sull'uno o sull'altro ossigeno: due strutture limite equivalenti, ordine di legame 1,5. (Con l'ottetto espanso si può scrivere anche O=S=O, con tutte le cariche formali zero.)

### Eccezioni e limiti

1. Perché PCl₅ esiste e NCl₅ no?

    ??? question "Soluzione"
        Il fosforo è del terzo periodo: è abbastanza grande e ha orbitali d disponibili per espandere l'ottetto. L'azoto è del secondo e non può superare 8 elettroni.

2. CO₂ ha legami polari: la molecola è polare?

    ??? question "Soluzione"
        No: la molecola è lineare e i due dipoli, uguali e opposti, si annullano.

3. Perché il modello di Lewis funziona bene solo per gli elementi leggeri?

    ??? question "Soluzione"
        Perché non tiene conto dei livelli energetici degli elettroni: finché gli elettroni sono pochi la semplificazione regge, poi serve un modello atomico più dettagliato.

---

!!! note "Vedi anche"
    - [Legame ionico e covalente](../chimica/09-legame-ionico-e-covalente.md) — elettronegatività e polarità dei legami.
    - [Geometria e ibridazione](../chimica/11-geometria-e-ibridazione.md) — dalla struttura di Lewis alla forma della molecola.
    - [Nomenclatura](../chimica/01-nomenclatura.md) — ossiacidi, anioni e sali.
