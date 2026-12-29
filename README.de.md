# GridRoll

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **Deutsch** · [Français](docs/languages/README.fr.md) · [Español](docs/languages/README.es.md) · [Português (Brasil)](docs/languages/README.pt-BR.md) · [한국어](docs/languages/README.ko.md) · [Italiano](docs/languages/README.it.md) · [Русский](docs/languages/README.ru.md) · [Polski](docs/languages/README.pl.md)

ZMK-Firmware für PandaKB GridRoll: 47 Tasten, linker Drehgeber, rechter PAW3222-Trackball, USB/Bluetooth sowie ZMK Studio und DYA Studio. **Rechts verbindet sich mit dem PC, links drahtlos mit rechts.** Der Gerätename ist **GridRoll**. PCB-Projekte, Schaltpläne, Leiterbahnen und interne Schaltungsunterlagen werden nicht verteilt.

[Standardbelegung und Schnellstart](#default-keymap)

## Aktualisieren

Ein erfolgreicher [Actions-Lauf](https://github.com/PandaKBLab/GridRoll-zmk-config/actions/workflows/build.yml) liefert die ZIP-Datei **GridRoll-firmware** mit diesen drei UF2-Dateien.

- `GridRoll-left.uf2`
- `GridRoll-right.uf2`
- `GridRoll-settings-reset.uf2`

Die normalen Dateien auf die entsprechende Hälfte schreiben. **Bei normalen Updates kein settings-reset verwenden**; Kopplungen und gespeicherte Einstellungen bleiben erhalten. Siehe [Erstinstallation](docs/first-flash.md). Artefakte sind 30 Tage verfügbar.

<a name="default-keymap"></a>

## Standardbelegung

<a name="quick-start"></a>

### Schnellstart

| Aktion | Tasteneingabe |
| --- | --- |
| Alle vier Pfeiltasten verwenden | **Fn** rechts neben Enter halten und rechts **M / , / . / /** für **← / ↓ / ↑ / →** antippen. |
| Zahlen und Symbole eingeben | **Symbols** neben der linken Leertaste halten. **1–0** liegen auf der Grundreihe, Symbole auf der obersten und dritten Reihe. |
| Bluetooth-Gerät wechseln | Rechts **Fn** halten und links **A / S / D / F / G** antippen, um Profil **0–4** auszuwählen. |
| Mit Tasten klicken | Den Ball bewegen und rechts **J** für Linksklick oder **K** für Rechtsklick antippen. Für manuelles Mouse **Fn** halten, links **B** antippen und Fn loslassen. Links **Esc** beendet die Ebene. |
| Zeiger präzise bewegen | In Mouse die Position der linken Leertaste beim Bewegen des Balls halten. Die Geschwindigkeit sinkt auf ein Viertel und kehrt beim Loslassen zurück. |
| Mit dem Trackball scrollen | In Base rechts **Fn** oder in Mouse rechts **M** halten und den Ball bewegen. |

GridRoll startet mit QWERTY und bietet acht Ebenen. L0–L3 sind belegt, L4–L7 sind editierbar. Auf den leeren Ebenen haben Tasten und Drehgeber standardmäßig keine Aktion.

[0 · Basis (QWERTY)](#layer-0) · [1 · Maus](#layer-1) · [2 · Symbole](#layer-2) · [3 · Funktion](#layer-3) · [4 · Eigene Ebene 4](#layer-4) · [5 · Eigene Ebene 5](#layer-5) · [6 · Eigene Ebene 6](#layer-6) · [7 · Eigene Ebene 7](#layer-7) · [Tastenkombinationen](#combos) · [Makros](#macros) · [Weitere Tastenfunktionen](#other-key-behaviors)

Ein normaler Eintrag zeigt die Aktion beim Drücken. `Hold L2/L3` aktiviert die Ebene beim Halten, `Go L0/L1` wechselt beim Drücken, `TRNS` reicht die Position an die nächste aktive niedrigere Ebene weiter und `—` bedeutet keine Aktion. Kleine Zahlen kennzeichnen Tastenpositionen, der Kreis die Trackballöffnung.

Untere Reihe: Ctrl, Alt, GUI, Mittelklick, Symbols, **Leertaste** | **Enter**, Fn, Trackballöffnung, Links, Unten, Rechts. Der frühere Enter-Platz rechts in Reihe 3 ist jetzt rechte Umschalttaste. [Alle Tastenwerte und Diagramme](docs/keymap.md).

Gespeicherte Studio-Belegungen überschreiben Quelltextvorgaben. Für die neue Belegung zuerst die bisherigen Zuweisungen notieren, dann **Restore Stock Settings für die Tastenbelegung in ZMK Studio** verwenden und speichern. Kein Kopplungsreset ist nötig. DYA-Drehgeberwerte separat ändern: L0–L2 Rad hoch/runter, L3 Lauter/leiser, L4–L7 keine Aktion.

<a name="layer-0"></a>

### 0 · Basis (QWERTY)

Beim Start aktiv. Linke Leertaste und rechte Eingabetaste sind normale Tasten. Unten rechts liegen die Pfeile Links, Unten und Rechts.

![L0 · Basis (QWERTY)](docs/keymap/layer-0.svg)

<a name="layer-1"></a>

### 1 · Maus

Den Ball außerhalb des Tippschutzfensters bewegen oder Fn halten und B antippen. Esc führt zu Base zurück.

![L1 · Maus](docs/keymap/layer-1.svg)

<a name="layer-2"></a>

### 2 · Symbole

Symbols direkt links neben der linken Leertaste halten. Die Grundreihe sendet Ziffern.

![L2 · Symbole](docs/keymap/layer-2.svg)

<a name="layer-3"></a>

### 3 · Funktion

Fn direkt rechts neben Enter halten. In Mouse M halten, um die Ebene für das Ballscrollen zu aktivieren. Die oberste Reihe sendet F1–F12.

![L3 · Funktion](docs/keymap/layer-3.svg)

<a name="layer-4"></a>

### 4 · Eigene Ebene 4

In ZMK Studio Tasten auf der gewünschten Ebene belegen. Einer gut erreichbaren Base-Taste **Momentary Layer** mit der Ebenennummer zuweisen und speichern. Die Taste zum Aufrufen der Ebene halten. Im Quellcode sind `&mo 4` bis `&mo 7` verfügbar.

![L4 · Eigene Ebene 4](docs/keymap/layer-4.svg)

<a name="layer-5"></a>

### 5 · Eigene Ebene 5

Tasten und Ebenenzugriff wie für [L4](#layer-4) beschrieben belegen.

![L5 · Eigene Ebene 5](docs/keymap/layer-5.svg)

<a name="layer-6"></a>

### 6 · Eigene Ebene 6

Tasten und Ebenenzugriff wie für [L4](#layer-4) beschrieben belegen.

![L6 · Eigene Ebene 6](docs/keymap/layer-6.svg)

<a name="layer-7"></a>

### 7 · Eigene Ebene 7

Tasten und Ebenenzugriff wie für [L4](#layer-4) beschrieben belegen.

![L7 · Eigene Ebene 7](docs/keymap/layer-7.svg)

<a name="combos"></a>

## Tastenkombinationen

Ab Werk sind keine Kombos eingerichtet. In DYA Studio unter **Keymap → Combos** die gleichzeitig zu drückenden Tasten und die gewünschte Aktion auswählen und speichern. Bis zu **8 Kombos** sind möglich.

Für Fn-Kürzel die Ebenentaste halten und dann die Zieltaste drücken. Eine Ballbewegung kann Mouse auch automatisch aktivieren.

<a name="macros"></a>

## Makros

Ab Werk sind weder Makros noch Tap Dances zugewiesen. Unter **Keymap** in DYA Studio lassen sich in **Macros** bis zu **8** Aktionsfolgen und in **Tapdances** bis zu **16** Belegungen je nach Anzahl der Tastendrücke einrichten. Das neue Makro oder den Tap Dance einer Taste zuweisen und **Save** wählen. Die normale Tastenbelegung lässt sich weiterhin in ZMK Studio bearbeiten.

<a name="other-key-behaviors"></a>

## Weitere Tastenfunktionen

Der linke Drehgeber scrollt in L0–L2 im Uhrzeigersinn nach oben und gegen den Uhrzeigersinn nach unten. In L3 regelt er die Lautstärke. Drücken sendet in Base einen Mittelklick.

Für `wheel_up` und `wheel_down` genügt eine **Tap Time** von **5 ms**. Jede Rastung des Drehgebers sendet sofort einen Scrollschritt. Der 16-ms-Hinweis in DYA betrifft periodisches Scrollen oder Bewegen des Mauszeigers (`&msc` oder `&mmv`). Dafür eine längere Zeit als das tatsächliche Auslöseintervall wählen, etwa **20 ms** bei einem Intervall von **16 ms**.

### Trackball

Standard ist der freigegebene native Wert **798 CPI, ungefähr 800 DPI**, ohne weitere Korrektur. Bei DYA-Skalierung 1/1 hält L1 links Reihe 4/Spalte 6 (Leertastenplatz) ein Viertel der normalen Geschwindigkeit, ungefähr **200 DPI**; Loslassen stellt die normale Geschwindigkeit her. J/K/H sind Links-/Rechts-/Mittelklick, L Zurück, Semikolon Vorwärts, U/I und O/P vertikales/horizontales Rad. M in Mouse oder Fn in Base halten aktiviert Ballscrollen. 200ms Tippschutz, 1200ms Mouse-Auslauf und Ziehschutz bleiben erhalten.

## USB, Bluetooth und Studio

Fn+A/S/D/F/G wählen BLE-Profile 0–4; Fn+Z löscht bei Bedarf nur die aktuelle Kopplung. Fn+X wählt USB, Fn+C BLE. Neue PC-USB-Erkennung bevorzugt USB automatisch, reines Laden erzwingt keinen Wechsel.

**Beide Studios bleiben entsperrt**, ohne Entsperrtaste oder erneute Sperre im Leerlauf/nach Trennung. Für [ZMK Studio](https://zmk.studio/) oder [DYA Studio](https://studio.dya.cormoran.works/) per Kabel die rechte USB-Buchse, USB-Ausgabe und den richtigen seriellen Port verwenden. Für Funk mit demselben PC gekoppelt bleiben, BLE-Ausgabe wählen und **Fn+V** drücken, dann in DYA erneut suchen.

Das Erkennungsfenster dauert höchstens **60 Sekunden**. Eine neue BLE-Hostverbindung oder Auswahl von BLE nach USB öffnet ebenfalls ein Fenster. Leerlauf, USB-Ausgabe, Trennung oder Ablauf beenden die zusätzliche Werbung. Normale Eingaben verlängern sie nicht endlos; bestehende GATT-Sitzungen werden dabei nicht absichtlich getrennt. Dies ist keine Entsperrtaste. Die Firmware korrigiert die fehlende Werbung bei verbundenem Host und ergänzt die Studio-UUID in der Scan-Antwort. Echte Windows-/Browser-Verbindung und Speichern müssen am Gerät geprüft werden. [Schritte und Grenzen](docs/studio-wireless.md).

## Energie und LEDs

Nach 30 s ohne Eingabe wechselt die Tastatur in den Leerlauf, im Akkubetrieb nach 30 min ohne Eingabe in den Tiefschlaf. Wenn beide Hälften schlafen, auf jeder Hälfte eine Taste drücken. Die Reihenfolge ist beliebig. Erst wenn die rechte Hälfte wieder mit der linken Hälfte und dem Computer verbunden ist, kann sie Eingaben der linken Hälfte weiterleiten. Der erste Tastendruck zum Aufwecken wird eventuell nicht als Eingabe erkannt. Das Aufwecken aus dem Tiefschlaf per Trackball oder Drehgeber ist nicht garantiert. USB-versorgte Hälften bleiben wach. Drahtlose Studio-Änderungen vor dem Schlaf speichern. Das Erkennungsfenster erzeugt keine künstliche Aktivität, dauerhafte Werbung oder zusätzliche Akkupolling-Schleife.

Rot zeigt rechts den PC-Verbindungszustand und auf jeder Seite deren niedrigen Akkustand; im Leerlauf/Schlaf aus. Blau bleibt die Hardware-Ladezyklusanzeige; Dunkelheit allein beweist keinen vollen Akku. [LED-Regeln](docs/led-status.md). Stromverbrauch, Bediengefühl und Aufwachen müssen am Gerät geprüft werden.

[Wartung](docs/maintenance.md) · [Prüfstatus](docs/validation.md). Abhängigkeiten bleiben festgeschrieben. Eigener Code unter [MIT](LICENSE), siehe [Drittanbieterhinweise](THIRD_PARTY_NOTICES.md).
