# Codifica dei caratteri

Un calcolatore sa trattare solo numeri. Per gestire lettere, simboli, colori o suoni bisogna stabilire una corrispondenza fra ogni oggetto e un numero, il suo **codice**. Questo capitolo spiega quanti bit servono per un insieme di oggetti, come funzionano i codici dei caratteri ASCII e Unicode, e perché a volte un testo si apre pieno di simboli strani.

!!! note "Prerequisiti"
    [Numeri interi in binario](02-numeri-interi-in-binario.md)

---

## 1. Dare un numero a ogni oggetto

Per rappresentare un insieme di oggetti non numerici si assegna a ciascuno un codice binario **univoco**: oggetti diversi, codici diversi. Il codice diventa la rappresentazione dell'oggetto dentro la macchina.

Con $N$ bit ci sono $2^N$ codici. Al contrario, per codificare $M$ oggetti servono

$$
N = \lceil \log_2 M \rceil \ \text{bit},
$$

cioè il più piccolo $N$ con $2^N \ge M$.

| oggetti | quanti | bit necessari |
| --- | --- | --- |
| giorni della settimana | 7 | 3 ($2^3 = 8$) |
| lettere minuscole dell'alfabeto inglese | 26 | 5 ($2^5 = 32$) |
| carte di un mazzo francese | 52 | 6 ($2^6 = 64$) |
| caratteri di una tastiera, con maiuscole e simboli | circa 100 | 7 ($2^7 = 128$) |

La scelta di **quale** codice dare a quale oggetto è arbitraria. Ma se due programmi o due calcolatori devono scambiarsi dati, devono usare la stessa tabella: per questo servono codifiche **standard**.

---

## 2. Il codice ASCII

Il testo è l'informazione scambiata più spesso, e la prima tabella standard per i caratteri è stata l'**ASCII** (*American Standard Code for Information Interchange*). Usa **7 bit**, quindi 128 codici, da 0 a 127.

| codici | contenuto |
| --- | --- |
| 0–31 e 127 | caratteri di **controllo**, che non si stampano |
| 32 | lo spazio |
| 48–57 | le cifre da `0` a `9` |
| 65–90 | le maiuscole da `A` a `Z` |
| 97–122 | le minuscole da `a` a `z` |
| gli altri | punteggiatura e simboli: `! " # $ % & ( ) * + , - . / : ; < = > ? @ [ ] _ { }`… |

La tabella ha una struttura utile:

- le lettere sono in ordine alfabetico e consecutive, quindi confrontare due codici equivale a confrontare l'ordine alfabetico (per lettere dello stesso tipo);
- maiuscola e minuscola della stessa lettera differiscono sempre di 32: `A` = 65, `a` = 97;
- le cifre sono consecutive, quindi il valore della cifra si ottiene sottraendo il codice di `0`: `'7'` ha codice 55, e $55 - 48 = 7$.

!!! warning "Attenzione"
    Il **carattere** `'7'` e il **numero** 7 sono cose diverse: il primo è memorizzato come 55. Per questo una cifra letta da tastiera va convertita in numero prima di farci dei conti.

### 2.1 I caratteri di controllo

Servivano in origine a comandare telescriventi e stampanti. Alcuni sono ancora in uso.

| codice | nome | significato |
| --- | --- | --- |
| 0 | NUL | carattere nullo |
| 9 | HT | tabulazione orizzontale (in Python `\t`) |
| 10 | LF | nuova riga, *line feed* (in Python `\n`) |
| 13 | CR | ritorno carrello, *carriage return* (in Python `\r`) |
| 27 | ESC | escape |

!!! info "Approfondimento"
    I sistemi operativi non sono d'accordo su come finisce una riga di un file di testo: Linux e macOS usano solo LF, Windows usa la coppia CR LF. Gli editor moderni capiscono entrambe le convenzioni, e Python legge `\r\n` come `\n` quando apre un file in modalità testo.

### 2.2 Le estensioni a 8 bit

L'ASCII non ha lettere accentate. Usando l'ottavo bit del byte si ottengono altri 128 codici, e sono nate molte estensioni diverse, ciascuna adatta a un gruppo di lingue (per l'Europa occidentale la più diffusa è stata Latin-1). Il problema è che lo stesso codice significa caratteri diversi in estensioni diverse: un testo scritto con una e letto con un'altra diventa illeggibile.

---

## 3. Unicode

**Unicode** risolve il problema alla radice: un'unica tabella con un numero, il **code point**, per ogni carattere di ogni lingua scritta, più simboli matematici, segni tecnici ed emoji. I code point si scrivono in esadecimale preceduti da `U+`.

| carattere | code point |
| --- | --- |
| `A` | U+0041 (65, come in ASCII) |
| `è` | U+00E8 |
| `π` | U+03C0 |
| `€` | U+20AC |
| `😀` | U+1F600 |

I code point vanno da U+0000 a U+10FFFF: servono **21 bit**, e lo spazio contiene più di un milione di posizioni. I primi 128 coincidono con l'ASCII.

### 3.1 UTF-8: Unicode su file

Unicode dice quale numero ha ogni carattere, non come scriverlo in byte. Usare sempre 4 byte per carattere sarebbe uno spreco enorme per testi in gran parte ASCII. La codifica più usata è **UTF-8**, che usa da 1 a 4 byte a seconda del carattere.

| code point | byte | forma dei byte | caratteri tipici |
| --- | --- | --- | --- |
| U+0000 – U+007F | 1 | `0xxxxxxx` | ASCII |
| U+0080 – U+07FF | 2 | `110xxxxx 10xxxxxx` | lettere latine accentate, greco, cirillico, ebraico, arabo |
| U+0800 – U+FFFF | 3 | `1110xxxx 10xxxxxx 10xxxxxx` | la maggior parte delle altre lingue, simboli come € |
| U+10000 – U+10FFFF | 4 | `11110xxx 10xxxxxx 10xxxxxx 10xxxxxx` | emoji e caratteri rari |

Le `x` si riempiono con i bit del code point. Esempio: `è` = U+00E8 = $000\,1110\,1000_2$ su 11 bit, che si divide in $00011$ e $101000$:

$$
\underbrace{110}_{\text{2 byte}}00011 \;\; \underbrace{10}_{\text{continua}}101000 = 11000011\;10101000 = \texttt{C3 A8}.
$$

Proprietà importanti:

- un file che contiene solo caratteri ASCII è identico in ASCII e in UTF-8;
- il primo byte dice quanti byte formano il carattere, e i byte di continuazione iniziano sempre con `10`: leggendo un file si capisce sempre dove inizia un carattere.

!!! info "Approfondimento"
    Ecco da dove vengono le scritte come `Ã¨` al posto di `è`: il testo è stato scritto in UTF-8 (byte `C3 A8`) e letto come Latin-1, dove `C3` è `Ã` e `A8` è `¨`. La cura è dichiarare la codifica giusta quando si apre il file ([capitolo 24](24-file-di-testo-e-csv.md)).

### 3.2 Caratteri in Python

In Python le stringhe sono sequenze di caratteri Unicode. Due funzioni passano dal carattere al suo code point e viceversa:

```python
print(ord("A"))        # 65
print(ord("€"))        # 8364
print(chr(97))         # a
print(chr(0x1F600))    # 😀

print(len("è"))                 # 1: un carattere
print("è".encode("utf-8"))      # b'\xc3\xa8': due byte
```

`encode` produce i byte di una stringa in una codifica, `decode` fa il contrario. Una stringa ha una lunghezza in caratteri; i byte che occupa su file dipendono dalla codifica.

---

## 4. Testo formattato e non formattato

Un file di testo può essere salvato in due modi molto diversi.

- **Non formattato** (testo semplice, `.txt`, `.py`, `.csv`): il file contiene solo i codici dei caratteri, uno dopo l'altro. Si apre con qualsiasi editor.
- **Formattato** (`.docx`, `.odt`, `.pdf`): oltre ai caratteri il file contiene le informazioni sull'aspetto (carattere tipografico, dimensioni, grassetto, margini, immagini), in un formato proprio del programma.

!!! warning "Attenzione"
    Il codice sorgente di un programma va scritto sempre in testo semplice, con un editor di codice. Un programma scritto in un elaboratore di testi non viene riconosciuto dall'interprete.

---

## 5. Immagini e suoni

Lo stesso principio, oggetto ↔ codice, vale per tutti gli altri tipi di dati.

- **Immagini**: un'immagine è una griglia di **pixel**, e ogni pixel ha un colore. Nella codifica più comune il colore è dato da tre intensità, rosso, verde e blu (RGB), ciascuna su 8 bit, cioè 256 livelli per canale e $2^{24} \approx 16{,}7$ milioni di colori. Un'immagine $1920 \times 1080$ senza compressione occupa $1920 \cdot 1080 \cdot 3 = 6\,220\,800$ byte, circa 6 MB.
- **Suoni**: un suono è una pressione che varia nel tempo. Si **campiona**, cioè se ne misura il valore a intervalli regolari, e ogni campione si scrive come numero intero. La qualità CD usa 44 100 campioni al secondo, 16 bit per campione, 2 canali: un minuto occupa $44\,100 \cdot 2 \cdot 2 \cdot 60 \approx 10{,}6$ MB.

I formati compressi (JPEG, PNG, MP3, MP4…) riducono queste dimensioni anche di dieci volte e più; come ci riescono è materia di corsi successivi.

---

## Esercizi

1. Una fabbrica produce 600 modelli di viti diverse. Quanti bit servono per dare a ognuno un codice? E se i modelli diventano 1100?

    ??? question "Soluzione"
        $2^9 = 512 < 600 \le 1024 = 2^{10}$: servono 10 bit. Per 1100 modelli, $1024 < 1100 \le 2048$: 11 bit.

2. Usando solo i codici ASCII delle lettere maiuscole e minuscole (A = 65, a = 97), scrivere i codici della parola `Bit` e quelli di `BIT`.

    ??? question "Soluzione"
        `B` = 66, `i` = 105, `t` = 116. `I` = 73, `T` = 84. Quindi `Bit` = 66 105 116 e `BIT` = 66 73 84.

3. Senza usare la tabella, quanto vale `ord('k') - ord('a')`? E che cosa restituisce `chr(ord('g') - 32)`?

    ??? question "Soluzione"
        Le lettere sono consecutive: `k` è l'undicesima lettera, quindi la differenza è 10. `ord('g') - 32` è il codice della maiuscola corrispondente, quindi il risultato è `'G'`.

4. Quanti byte occupa in UTF-8 la stringa `"Perché 3€?"`?

    ??? question "Soluzione"
        Caratteri ASCII: `P e r c h  spazio 3 ?` = 8 caratteri da 1 byte. `é` richiede 2 byte, `€` 3 byte. Totale $8 + 2 + 3 = 13$ byte, per 10 caratteri.

5. Codificare a mano in UTF-8 il carattere `π` (U+03C0).

    ??? question "Soluzione"
        U+03C0 sta fra U+0080 e U+07FF: 2 byte. Su 11 bit: $011\,1100\,0000_2$, diviso in $01111$ e $000000$. Byte: $110\,01111 = \texttt{CF}$ e $10\,000000 = \texttt{80}$. Quindi `CF 80`.

6. Una foto in bianco e nero da $800 \times 600$ pixel usa 256 livelli di grigio. Quanto occupa senza compressione?

    ??? question "Soluzione"
        256 livelli richiedono 8 bit, cioè 1 byte per pixel. $800 \times 600 = 480\,000$ byte, circa 469 KiB.

---

!!! note "Vedi anche"
    [Stringhe](11-stringhe.md) — come si lavora con i caratteri in Python, compresi `ord`, `chr` e le sequenze di escape.
