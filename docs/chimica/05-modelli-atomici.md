# I modelli atomici

Come si è arrivati a capire com'è fatto un atomo: dall'elettrone di Thomson al nucleo di Rutherford, fino alle orbite quantizzate di Bohr e agli spettri atomici. Il filo conduttore è il metodo scientifico: si formula un'ipotesi a partire da un'osservazione e la si mette alla prova con un esperimento. Ogni modello nasce dal fallimento del precedente.

!!! note "Prerequisiti"
    Nessuno in particolare; serve un po' di fisica di base (forza elettrica, energia, onde).

---

## 1. Le particelle dell'atomo

| Particella | Massa relativa | Carica relativa |
| --- | --- | --- |
| Protone | 1 | +1 |
| Neutrone | 1 | 0 |
| Elettrone | 1/1840 | −1 |

!!! warning "Attenzione"
    In unità di massa atomica l'elettrone pesa $5{,}486 \times 10^{-4}$ u, cioè circa 1/1840 della massa del protone. Lo si verifica dividendo la sua massa, $9{,}109 \times 10^{-28}$ g, per il valore di 1 u, $1{,}66054 \times 10^{-24}$ g. Un esponente sbagliato (per esempio $10^{-24}$ u) è un refuso frequente.

---

## 2. Il modello di Thomson

!!! tip "Da ricordare"
    L'atomo è una sfera in cui la carica positiva è distribuita in modo uniforme in tutto il volume; gli elettroni, piccolissimi, vi sono immersi come i canditi in un panettone. Le cariche negative e positive si bilanciano e l'atomo è neutro.

J. J. Thomson scoprì l'elettrone nel 1897 studiando i raggi catodici e propose questo modello nel 1904 (in inglese *plum pudding model*). È molto semplice e molto incompleto.

### 2.1 I raggi catodici

I **raggi catodici** compaiono quando si applica una differenza di potenziale fra due elettrodi in un tubo in cui è stato fatto il vuoto.

1. Il catodo (polo negativo) emette un fascio di particelle.
2. Il fascio è attratto verso l'anodo (polo positivo) e passa attraverso un foro.
3. Il fascio colpisce uno schermo fluorescente in un punto preciso: si comporta come un insieme di particelle.
4. Facendolo passare in un campo elettrico e magnetico e regolando i campi finché la traiettoria torna rettilinea, si misura il rapporto fra carica e massa delle particelle: $e/m = 1{,}76 \times 10^{8}$ C/g.

I raggi sono identici qualunque sia il metallo del catodo: l'elettrone è un costituente universale della materia. L'esperimento però dà solo il rapporto $e/m$, non la carica né la massa separatamente.

### 2.2 L'esperimento di Millikan

Serve a misurare la **carica elementare**, cioè la carica di un singolo elettrone. È l'esperimento della goccia d'olio.

| Fase | Che cosa succede |
| --- | --- |
| Nebulizzazione | Minuscole gocce d'olio vengono spruzzate fra le armature di un condensatore. |
| Carica | Le gocce si caricano elettricamente: ciascuna porta un certo numero di cariche. |
| Bilanciamento | Sulla goccia agiscono il peso, che la fa cadere, e la forza elettrica. Regolando il campo la goccia resta sospesa. |
| Misura | All'equilibrio le due forze sono uguali: nota la massa della goccia (ricavata dalla sua velocità di caduta), si ricava la carica. |

!!! tip "Da ricordare: la carica è quantizzata"
    Confrontando gocce diverse, la carica non varia in modo continuo: è sempre un multiplo intero di una quantità minima, la **carica elementare**

    $$
    e = 1{,}602 \times 10^{-19}\ \text{C}
    $$

    L'elettrone porta per convenzione la carica $-e$.

Mettendo insieme i due esperimenti si ottiene finalmente la massa dell'elettrone:

$$
m_e = \frac{e}{e/m} = \frac{1{,}602 \times 10^{-19}\ \text{C}}{1{,}76 \times 10^{8}\ \text{C/g}} = 9{,}10 \times 10^{-28}\ \text{g}
$$

---

## 3. Il modello di Rutherford

Il modello di Thomson era ragionevole, ma non era mai stato messo alla prova. Lo fece Rutherford.

### 3.1 L'esperimento

Un fascio di **particelle α** viene sparato contro una sottile lamina d'oro, circondata da uno schermo che registra dove arrivano le particelle (uno schermo di solfuro di zinco, che emette un piccolo lampo di luce a ogni impatto). Le particelle α sono nuclei di elio, ⁴He²⁺: due protoni e due neutroni, senza elettroni, quindi con carica +2. Sono relativamente pesanti e veloci, ed è per questo che il loro comportamento è informativo. Venivano da una sostanza radioattiva schermata in un blocco di piombo.

L'esperimento fu condotto da Geiger e Marsden nel 1909 e interpretato da Rutherford nel 1911.

**Che cosa ci si aspettava.** Se la carica positiva fosse diffusa in tutto il volume, le particelle avrebbero attraversato la lamina quasi in linea retta.

**Che cosa si osservò.**

- La maggior parte delle particelle attraversa la lamina senza deviare.
- Alcune vengono deviate: passando vicino a un'altra carica, una particella carica viene respinta o attratta e cambia traiettoria.
- Alcune **rimbalzano**, tornando quasi indietro. È l'osservazione decisiva.

!!! tip "Da ricordare: esiste il nucleo"
    Una particella può rimbalzare solo se urta qualcosa di massiccio e concentrato. Nell'atomo c'è un **nucleo** in cui sono concentrate quasi tutta la massa e tutta la carica positiva. Gli elettroni gli stanno intorno, lontani, e l'atomo è fatto per la maggior parte di spazio vuoto: per questo quasi tutte le particelle passano indisturbate.

Il numero di protoni varia da elemento a elemento, e in un atomo neutro gli elettroni sono tanti quanti i protoni. Mancava però un pezzo: nel nucleo ci sono anche particelle di massa simile al protone ma senza carica, i **neutroni**, scoperti da Chadwick nel 1932.

### 3.2 Il problema del modello planetario

Nel modello di Rutherford l'elettrone ruota intorno al nucleo come un pianeta intorno al Sole. Ma la fisica classica prevede che una carica in moto accelerato (e un moto circolare è accelerato) **irraggi energia**.

!!! warning "La contraddizione"
    Se l'elettrone perde energia, la sua orbita si stringe e l'elettrone finisce per cadere sul nucleo: l'atomo dovrebbe collassare in una frazione di secondo. Gli atomi evidentemente non collassano, quindi al modello manca qualcosa.

---

## 4. La quantizzazione dell'energia

!!! tip "Da ricordare: l'ipotesi di Planck"
    A livello atomico l'energia non varia in modo continuo, ma solo per pacchetti discreti, i **quanti**. L'energia di un quanto di radiazione di frequenza $\nu$ è

    $$
    E = h\,\nu \qquad h = 6{,}626 \times 10^{-34}\ \text{J·s}
    $$

    dove $h$ è la costante di Planck.

Planck formulò l'ipotesi nel 1900 per spiegare la luce emessa dai corpi caldi (vedi [Orbitali e numeri quantici](../chimica/06-orbitali-e-numeri-quantici.md)). Per la radiazione valgono anche $c = \lambda\,\nu$ e quindi $E = hc/\lambda$, con $c = 3{,}00 \times 10^{8}$ m/s.

---

## 5. Il modello di Bohr

Bohr (1913) aggiunge la quantizzazione al modello di Rutherford.

!!! tip "Da ricordare: gli stati stazionari"
    1. L'elettrone ruota intorno al nucleo solo su certe orbite permesse. Finché percorre una di queste orbite, l'elettrone **non perde energia**: l'atomo è stabile.
    2. L'elettrone cambia energia solo saltando da un'orbita all'altra, e assorbe o emette esattamente la differenza di energia fra le due:

    $$
    \Delta E = E_\text{finale} - E_\text{iniziale} = h\,\nu
    $$

Si parla ancora di **orbite** e non di orbitali, perché il moto dell'elettrone è descritto in parte con la fisica classica: il modello di Bohr sta a metà strada fra fisica classica e quantistica.

| Salto | Energia | Stato dell'atomo |
| --- | --- | --- |
| Da un'orbita interna a una esterna (es. n = 3 → 4) | assorbe energia | passa a uno stato eccitato |
| Da un'orbita esterna a una interna | emette un fotone | torna verso lo stato fondamentale |

All'atomo si può dare energia irraggiandolo con una radiazione opportuna oppure scaldandolo.

**Perché lo stato eccitato non dura.** Nello **stato fondamentale** tutti gli elettroni occupano le orbite più vicine al nucleo: sono attratti di più e stanno a energia più bassa. Meno energia vuol dire più stabilità, ed è lo stato in cui l'atomo si trova se non riceve energia dall'esterno. Lo stato eccitato è instabile: l'elettrone torna all'orbita di partenza restituendo esattamente l'energia assorbita, sotto forma di fotone. È l'origine delle emissioni luminose.

### 5.1 Il numero quantico principale

Le orbite permesse sono individuate dal **numero quantico principale** $n = 1, 2, 3, \ldots$. Più $n$ è grande, più l'orbita è ampia, lontana dal nucleo e a energia alta. La condizione che seleziona le orbite è la quantizzazione del momento angolare:

$$
m\,v\,r = n\,\frac{h}{2\pi}
$$

Da qui Bohr ricavò le energie dell'atomo di idrogeno:

$$
E_n = -\frac{2{,}18 \times 10^{-18}\ \text{J}}{n^2} = -\frac{13{,}6\ \text{eV}}{n^2}
$$

(1 eV = $1{,}602 \times 10^{-19}$ J.) Il segno negativo dice che l'elettrone è legato al nucleo: per liberarlo del tutto, portandolo a $n = \infty$, servono 13,6 eV, l'energia di ionizzazione dell'idrogeno. I livelli si infittiscono al crescere di $n$.

---

## 6. Gli spettri atomici

Il modello di Bohr spiega gli spettri dell'idrogeno: è la sua verifica sperimentale.

| Tipo di spettro | Che cos'è | Esempio |
| --- | --- | --- |
| Continuo | contiene tutte le lunghezze d'onda | la luce del Sole scomposta da un prisma |
| A righe (discreto) | contiene solo alcune lunghezze d'onda ben precise | la luce emessa da un gas eccitato |

Lo spettro elettromagnetico va dai raggi gamma e X, ad alta energia, alle onde radio, a bassa energia; la luce visibile ne è una fetta stretta, fra circa 400 nm (violetto) e 700 nm (rosso).

**Come si ottiene uno spettro di emissione.** Si prende un gas, per esempio idrogeno a bassa pressione in un'ampolla, e lo si eccita scaldandolo o con una scarica elettrica. Gli elettroni salgono a livelli più alti, poi ricadono emettendo luce. Scomposta, la luce mostra righe colorate: ogni elemento ha le sue, come un'impronta digitale.

**Lo spettro di assorbimento** è il rovescio: facendo passare luce bianca attraverso un gas freddo, si vedono righe scure proprio alle lunghezze d'onda che quel gas emetterebbe. È così che si riconoscono gli elementi presenti nell'atmosfera del Sole e delle stelle.

### 6.1 Lo spettro dell'idrogeno

L'idrogeno ha un solo elettrone, che nello stato fondamentale sta a n = 1. In un campione di gas ci sono moltissimi atomi, e ciascun elettrone può salire a n = 2, 3, 4…: sono possibili molte transizioni diverse, e ognuna dà una riga.

Le righe seguono una formula empirica, trovata prima di Bohr (formula di **Rydberg**):

$$
\frac{1}{\lambda} = R_H \left( \frac{1}{n_1^2} - \frac{1}{n_2^2} \right) \qquad R_H = 1{,}097 \times 10^{7}\ \text{m}^{-1}, \quad n_2 > n_1
$$

Il successo di Bohr è averla ricavata: ogni riga è il salto fra due livelli, e $hc R_H = 2{,}18 \times 10^{-18}$ J è proprio la costante delle energie $E_n$.

Ogni valore di $n_1$ dà una **serie**:

| Serie | Livello di arrivo | Regione |
| --- | --- | --- |
| Lyman | n₁ = 1 | ultravioletto |
| Balmer | n₁ = 2 | visibile |
| Paschen | n₁ = 3 | infrarosso |

Le righe visibili sono quattro, tutte della serie di Balmer:

| Transizione | λ | Colore |
| --- | --- | --- |
| 3 → 2 | 656 nm | rosso |
| 4 → 2 | 486 nm | azzurro-verde |
| 5 → 2 | 434 nm | blu-violetto |
| 6 → 2 | 410 nm | violetto |

### Esempio svolto

**Testo.** Calcola la lunghezza d'onda e l'energia del fotone emesso nella transizione dell'idrogeno da n = 5 a n = 2.

**Svolgimento.**

1. $1/\lambda = 1{,}097 \times 10^{7} \times (1/4 - 1/25) = 1{,}097 \times 10^{7} \times 0{,}21 = 2{,}304 \times 10^{6}\ \text{m}^{-1}$.
2. $\lambda = 4{,}34 \times 10^{-7}$ m = 434 nm.
3. $E = hc/\lambda = (6{,}626 \times 10^{-34} \times 3{,}00 \times 10^{8}) / 4{,}34 \times 10^{-7} = 4{,}58 \times 10^{-19}$ J.
4. Verifica con i livelli di Bohr: $E_5 - E_2 = -2{,}18 \times 10^{-18} (1/25 - 1/4) = 4{,}58 \times 10^{-19}$ J.

**Risultato.** 434 nm, la riga blu-violetta; ogni fotone porta $4{,}58 \times 10^{-19}$ J.

L'ångström (1 Å = $10^{-10}$ m = 0,1 nm) non fa parte del Sistema Internazionale, ma in chimica si usa moltissimo perché i raggi atomici valgono qualche ångström. Prende il nome da Anders Ångström, che studiò proprio gli spettri.

### 6.2 Gli spettri nella pratica

| Applicazione | Come funziona |
| --- | --- |
| Saggio alla fiamma | Un sale messo in una fiamma la colora con lo spettro di emissione dei suoi ioni: sodio giallo, potassio lilla, rame verde-azzurro, stronzio rosso. Serve a riconoscere metalli alcalini, alcalino-terrosi e alcuni di transizione. |
| Lampade al sodio | Emettono luce quasi monocromatica giallo-arancione a 589 nm, la riga del sodio, con un'efficienza luminosa molto alta. |
| Lampade a scarica | Un gas (per esempio vapori di mercurio) eccitato da una scarica elettrica emette le sue righe. |
| Spettroscopia di assorbimento atomico | Tecnica strumentale che misura, in modo qualitativo e quantitativo, gli ioni metallici in soluzione. Si usa per cercare metalli pesanti (As, Pb, Hg, Cu, Cr, Ni), tossici anche in tracce, nelle acque e negli alimenti. |

### 6.3 Dove Bohr fallisce

Il modello funziona benissimo per l'idrogeno e per gli ioni con un solo elettrone (He⁺, Li²⁺), ma fallisce già con l'elio neutro: appena gli elettroni sono più di uno, le previsioni non tornano più con gli spettri. Il limite di fondo è che conserva l'idea classica di **traiettoria**. Il superamento arriva con la meccanica quantistica, dove le orbite diventano orbitali: regioni di spazio in cui è probabile trovare l'elettrone.

---

## Esercizi

1. Quale osservazione dell'esperimento di Rutherford è incompatibile con il modello di Thomson, e perché?

    ??? question "Soluzione"
        Il rimbalzo di alcune particelle α: richiede una massa concentrata, incompatibile con una carica positiva diffusa in tutto il volume.

2. Perché il modello planetario classico prevede il collasso dell'atomo?

    ??? question "Soluzione"
        Una carica in moto accelerato irraggia energia: l'elettrone perderebbe energia e cadrebbe sul nucleo.

3. Che cosa aggiunge Bohr al modello di Rutherford?

    ??? question "Soluzione"
        Gli stati stazionari: su un'orbita permessa l'elettrone non perde energia, e cambia energia solo con salti quantizzati.

4. Un elettrone dell'idrogeno passa da n = 4 a n = 2. Assorbe o emette energia? Che cosa si osserva?

    ??? question "Soluzione"
        Emette, perché si avvicina al nucleo. Si osserva una riga a 486 nm, azzurro-verde (serie di Balmer).

5. Calcola la lunghezza d'onda della riga dell'idrogeno per la transizione n = 4 → n = 2.

    ??? question "Soluzione"
        $1/\lambda = 1{,}097 \times 10^{7} \times (1/4 - 1/16) = 2{,}057 \times 10^{6}\ \text{m}^{-1}$ → λ = 486 nm.

6. Qual è l'energia, in joule, dell'elettrone dell'idrogeno nel livello n = 2? Quanta energia serve per ionizzare un atomo di idrogeno che si trova in quel livello?

    ??? question "Soluzione"
        $E_2 = -2{,}18 \times 10^{-18} / 4 = -5{,}45 \times 10^{-19}$ J. Per ionizzarlo bisogna portarlo a energia zero: servono $5{,}45 \times 10^{-19}$ J.

7. Combinando i risultati di Thomson e di Millikan, quanti elettroni ci sono in 1,00 g di elettroni? Quanti coulomb di carica portano in tutto?

    ??? question "Soluzione"
        $1{,}00 / 9{,}11 \times 10^{-28} = 1{,}10 \times 10^{27}$ elettroni; carica totale $1{,}10 \times 10^{27} \times 1{,}602 \times 10^{-19} = 1{,}76 \times 10^{8}$ C, che è proprio il rapporto $e/m$ in C/g.

8. Una riga dello spettro dell'idrogeno cade a 97,2 nm. A quale serie appartiene? Da quale livello parte l'elettrone?

    ??? question "Soluzione"
        97 nm è nell'ultravioletto: serie di Lyman ($n_1 = 1$). $1/\lambda = 1{,}029 \times 10^{7}$ m⁻¹ → $1 - 1/n_2^2 = 1{,}029 \times 10^{7} / 1{,}097 \times 10^{7} = 0{,}938$ → $1/n_2^2 = 0{,}062$ → $n_2 = 4$.

---

!!! note "Vedi anche"
    - [Orbitali e numeri quantici](../chimica/06-orbitali-e-numeri-quantici.md) — dal modello di Bohr alla meccanica quantistica.
