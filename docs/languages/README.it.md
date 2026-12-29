# GridRoll

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](../../README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · **Italiano** · [Русский](README.ru.md) · [Polski](README.pl.md)

Firmware ZMK per PandaKB GridRoll a 47 tasti, con encoder a sinistra, trackball PAW3222 a destra e connessione USB o Bluetooth. **La metà destra si collega al computer come GridRoll. La sinistra si collega senza fili alla destra.** Il repository contiene il firmware e la documentazione.

[Mappa predefinita e guida rapida](#default-keymap)

## Download e aggiornamenti

Apri un’esecuzione riuscita su [GitHub Actions](https://github.com/PandaKBLab/GridRoll-zmk-config/actions/workflows/build.yml) e scarica l’unico ZIP **GridRoll-firmware**. Contiene tre file UF2.

- `GridRoll-left.uf2`
- `GridRoll-right.uf2`
- `GridRoll-settings-reset.uf2`

Installa il file sinistro o destro sulla metà corrispondente. **Usa settings-reset solo per cancellare impostazioni e abbinamenti.** Un aggiornamento normale li conserva. Per un nuovo modulo E73/nRF52840, segui la [prima installazione](../first-flash.md). I file restano disponibili per 30 giorni.

<a name="default-keymap"></a>

## Mappa predefinita

<a name="quick-start"></a>

### Guida rapida

| Operazione | Tasti da premere |
| --- | --- |
| Usare tutte e quattro le frecce | Tieni premuto **Fn** accanto a Invio sulla metà destra e premi **M / , / . / /** a destra per **← / ↓ / ↑ / →**. |
| Digitare numeri e simboli | Tieni premuto **Symbols** accanto alla barra spaziatrice sinistra. I numeri **1–0** sono nella riga di riposo. I simboli sono nella prima e nella terza riga. |
| Cambiare dispositivo Bluetooth | Tieni premuto **Fn** a destra e premi **A / S / D / F / G** a sinistra per selezionare il profilo **0–4**. |
| Fare clic da tastiera | Muovi la sfera e premi **J** o **K** a destra per il clic sinistro o destro. Per entrare in Mouse manualmente, tieni premuto Fn, premi **B** a sinistra e rilascia Fn. Premi **Esc** a sinistra per uscire. |
| Spostare il puntatore con precisione | In Mouse, tieni premuto il tasto nella posizione della barra spaziatrice sinistra mentre muovi la sfera. La velocità si riduce a un quarto fino al rilascio. |
| Scorrere con il trackball | Muovi la sfera tenendo premuto **Fn** a destra in Base o **M** a destra in Mouse. |

La Base è QWERTY e sono disponibili otto livelli. L0–L3 sono configurati. L4–L7 sono modificabili e in origine non hanno azioni assegnate ai tasti o all’encoder.

[0 · Base (QWERTY)](#layer-0) · [1 · Mouse](#layer-1) · [2 · Simboli](#layer-2) · [3 · Funzioni](#layer-3) · [4 · Livello personalizzato 4](#layer-4) · [5 · Livello personalizzato 5](#layer-5) · [6 · Livello personalizzato 6](#layer-6) · [7 · Livello personalizzato 7](#layer-7) · [Combinazioni](#combos) · [Macro](#macros) · [Altre funzioni dei tasti](#other-key-behaviors)

Un’etichetta semplice indica l’azione alla pressione. `Hold L2/L3` attiva il livello finché il tasto è premuto, `Go L0/L1` cambia livello alla pressione, `TRNS` usa l’assegnazione del successivo livello inferiore attivo e `—` indica nessuna azione. I numeri piccoli identificano le posizioni fisiche. Il cerchio indica l’apertura del trackball.

[Assegnazioni esatte](../keymap.md)

La mappa salvata ha la precedenza. Per tornare alla mappa di fabbrica, annota le assegnazioni e usa **Restore Stock Settings** per la mappa in ZMK Studio, poi salva. Gli abbinamenti restano in memoria. DYA gestisce separatamente le impostazioni dell’encoder. I valori iniziali sono scorrimento in L0–L2, volume in L3 e nessuna azione in L4–L7.

<a name="layer-0"></a>

### 0 · Base (QWERTY)

Attivo all’accensione. Spazio a sinistra e Invio a destra sono tasti normali. In basso a destra ci sono le frecce sinistra, giù e destra.

![L0 · Base (QWERTY)](../keymap/layer-0.svg)

<a name="layer-1"></a>

### 1 · Mouse

Muovi la sfera dopo l’intervallo di protezione durante la digitazione oppure tieni premuto Fn e premi B. Esc riporta a Base.

![L1 · Mouse](../keymap/layer-1.svg)

<a name="layer-2"></a>

### 2 · Simboli

Tieni premuto Symbols, a sinistra dello Spazio sinistro. La riga di riposo inserisce i numeri.

![L2 · Simboli](../keymap/layer-2.svg)

<a name="layer-3"></a>

### 3 · Funzioni

Tieni premuto Fn, a destra di Invio. In Mouse, tieni premuto M per scorrere con la sfera. La riga superiore invia F1–F12.

![L3 · Funzioni](../keymap/layer-3.svg)

<a name="layer-4"></a>

### 4 · Livello personalizzato 4

In ZMK Studio, assegna i tasti al livello desiderato e imposta **Momentary Layer** con il suo numero su un tasto accessibile di Base. Salva e tieni premuto il tasto assegnato per usare il livello. Nel sorgente puoi usare da `&mo 4` a `&mo 7`.

![L4 · Livello personalizzato 4](../keymap/layer-4.svg)

<a name="layer-5"></a>

### 5 · Livello personalizzato 5

Assegna i tasti e l’accesso al livello come in [L4](#layer-4).

![L5 · Livello personalizzato 5](../keymap/layer-5.svg)

<a name="layer-6"></a>

### 6 · Livello personalizzato 6

Assegna i tasti e l’accesso al livello come in [L4](#layer-4).

![L6 · Livello personalizzato 6](../keymap/layer-6.svg)

<a name="layer-7"></a>

### 7 · Livello personalizzato 7

Assegna i tasti e l’accesso al livello come in [L4](#layer-4).

![L7 · Livello personalizzato 7](../keymap/layer-7.svg)

<a name="combos"></a>

## Combinazioni

Non ci sono combinazioni predefinite. In DYA Studio apri **Keymap → Combos**, scegli i tasti da premere insieme e l’azione da eseguire, quindi salva. Puoi impostare fino a **8 combinazioni**.

Per le scorciatoie Fn, tieni premuto il tasto del livello e premi il tasto desiderato. La sfera può anche attivare Mouse automaticamente.

<a name="macros"></a>

## Macro

La mappa predefinita non assegna macro o azioni a pressioni multiple. In **Keymap** di DYA Studio, usa **Macros** per creare fino a **8 sequenze** e **Tapdances** per definire fino a **16 comportamenti** che variano in base al numero di pressioni. Assegna ogni macro o Tap Dance a un tasto e seleziona **Save**. Puoi continuare a usare ZMK Studio per rimappare i tasti.

<a name="other-key-behaviors"></a>

## Altre funzioni dei tasti

L’encoder sinistro scorre verso l’alto o il basso (rotazione oraria o antioraria) in L0–L2 e regola il volume in L3. Premendolo in Base si ottiene il clic centrale.

Per `wheel_up` e `wheel_down` lascia **Tap Time** a **5 ms**. Ogni scatto dell’encoder invia subito un evento di scorrimento. L’avviso di 16 ms di DYA riguarda lo scorrimento o il movimento periodico del puntatore (`&msc` o `&mmv`). Per queste azioni scegli una durata superiore al periodo di attivazione, ad esempio **20 ms** se il periodo è di **16 ms**.

La risoluzione nativa è **798 CPI**. La protezione durante la digitazione dura 200 ms. Mouse si disattiva dopo 1200 ms senza attività del mouse e resta attivo durante il trascinamento. In modalità precisione, con scala DYA 1/1, equivale a circa 200 DPI. DYA permette di regolare puntatore, scorrimento ed encoder.

## USB, Bluetooth e Studio

Entrambi gli editor consentono di modificare la mappa senza un tasto di sblocco. Per usare [ZMK Studio](https://zmk.studio/) o [DYA Studio](https://studio.dya.cormoran.works/) via cavo, collega l’USB a destra, scegli l’uscita con **Fn+X** e seleziona la porta seriale. La nuova connessione USB riconosciuta ha la precedenza. Per DYA senza fili, abbina il computer, scegli il suo profilo, seleziona BLE con **Fn+C**, apri il rilevamento con **Fn+V** per un massimo di 60 s e ripeti la ricerca. **Fn+Z** cancella l’abbinamento del profilo attivo.

## Alimentazione e LED

A batteria, la tastiera entra in inattività dopo 30 s e in sospensione profonda dopo 30 min di inattività. Se entrambe le metà sono in sospensione, premi un tasto su ciascuna, in qualsiasi ordine, per riattivarle. La metà destra deve ricollegarsi alla metà sinistra e al computer per trasmettere i comandi della metà sinistra. La prima pressione di un tasto potrebbe servire solo a riattivare la metà corrispondente. Il rosso indica lo stato della connessione a destra o la batteria scarica della metà interessata. Il blu indica il ciclo di carica.

[Studio senza fili](../studio-wireless.md) · [LED](../led-status.md) · [Compatibilità](../hardware.md) · [Verifica](../validation.md) · [Licenze di terze parti](../../THIRD_PARTY_NOTICES.md)

Il codice originale è distribuito con licenza [MIT](../../LICENSE). Il registro di verifica riporta le compilazioni e le prove fisiche ancora da eseguire.
