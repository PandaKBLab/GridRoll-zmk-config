# GridRoll

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](../../README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Polski**

Firmware ZMK dla PandaKB GridRoll z 47 klawiszami, enkoderem po lewej, trackballem PAW3222 po prawej oraz USB i Bluetooth. **Prawa połowa łączy się z komputerem jako GridRoll. Lewa łączy się bezprzewodowo z prawą.** Repozytorium zawiera firmware i dokumentację.

[Domyślny układ klawiszy i szybki start](#default-keymap)

## Pobieranie i aktualizacja

Otwórz udany przebieg w [GitHub Actions](https://github.com/PandaKBLab/GridRoll-zmk-config/actions/workflows/build.yml) i pobierz jeden plik ZIP **GridRoll-firmware**. Zawiera trzy pliki UF2.

- `GridRoll-left.uf2`
- `GridRoll-right.uf2`
- `GridRoll-settings-reset.uf2`

Wgraj lewy i prawy plik do odpowiadających im połówek. **Używaj settings-reset tylko do wyczyszczenia ustawień i parowań.** Zwykła aktualizacja zachowuje te dane. Dla nowego modułu E73/nRF52840 wykonaj [pierwszą instalację](../first-flash.md). Pliki są dostępne przez 30 dni.

<a name="default-keymap"></a>

## Domyślny układ klawiszy

<a name="quick-start"></a>

### Szybki start

| Co chcesz zrobić | Które klawisze nacisnąć |
| --- | --- |
| Użyć wszystkich czterech strzałek | Przytrzymaj **Fn** obok prawego Enter i naciśnij po prawej **M / , / . / /**, aby uzyskać **← / ↓ / ↑ / →**. |
| Wpisać cyfry i symbole | Przytrzymaj **Symbols** obok lewej spacji. Cyfry **1–0** są w rzędzie bazowym. Symbole są w górnym i trzecim rzędzie. |
| Zmienić urządzenie Bluetooth | Przytrzymaj prawy **Fn** i naciśnij po lewej **A / S / D / F / G**, aby wybrać profil **0–4**. |
| Klikać z klawiatury | Porusz kulką, a następnie naciśnij po prawej **J**, aby kliknąć lewym, lub **K**, aby kliknąć prawym przyciskiem. Aby ręcznie wejść do Mouse, przytrzymaj Fn, naciśnij lewe **B** i puść Fn. Naciśnij lewy **Esc**, aby wyjść. |
| Precyzyjnie przesuwać wskaźnik | W Mouse przytrzymaj klawisz w pozycji lewej spacji i porusz kulką. Szybkość spada do jednej czwartej i wraca po zwolnieniu klawisza. |
| Przewijać trackballem | Poruszaj kulką, przytrzymując prawy **Fn** w Base lub prawe **M** w Mouse. |

Warstwa podstawowa używa QWERTY. Dostępnych jest osiem warstw. L0–L3 mają ustawienia fabryczne, a L4–L7 można edytować. Klawisze i obrót enkodera w pustych warstwach początkowo nie wykonują akcji.

[0 · Podstawowa (QWERTY)](#layer-0) · [1 · Mysz](#layer-1) · [2 · Symbole](#layer-2) · [3 · Funkcje](#layer-3) · [4 · Warstwa własna 4](#layer-4) · [5 · Warstwa własna 5](#layer-5) · [6 · Warstwa własna 6](#layer-6) · [7 · Warstwa własna 7](#layer-7) · [Kombinacje klawiszy](#combos) · [Makra](#macros) · [Pozostałe działania klawiszy](#other-key-behaviors)

Zwykła etykieta oznacza akcję po naciśnięciu. `Hold L2/L3` włącza warstwę podczas trzymania, `Go L0/L1` przełącza po naciśnięciu, `TRNS` używa przypisania kolejnej niższej aktywnej warstwy, a `—` oznacza brak akcji. Małe liczby oznaczają pozycje fizyczne, a okrąg oznacza otwór trackballa.

[Dokładne przypisania](../keymap.md)

Zapisany układ ma pierwszeństwo. Aby przywrócić układ fabryczny, zanotuj poprzednie przypisania, wybierz **Restore Stock Settings** dla układu w ZMK Studio i zapisz. Parowania pozostają zapisane. DYA zapisuje ustawienia enkodera osobno. Domyślnie L0–L2 przewijają, L3 reguluje głośność, a L4–L7 nie mają przypisanej akcji.

<a name="layer-0"></a>

### 0 · Podstawowa (QWERTY)

Aktywna po włączeniu. Lewa spacja i prawy Enter są zwykłymi klawiszami. Na dole po prawej są strzałki w lewo, w dół i w prawo.

![L0 · Podstawowa (QWERTY)](../keymap/layer-0.svg)

<a name="layer-1"></a>

### 1 · Mysz

Porusz kulką po czasie ochrony pisania lub przytrzymaj Fn i naciśnij B. Esc wraca do Base.

![L1 · Mysz](../keymap/layer-1.svg)

<a name="layer-2"></a>

### 2 · Symbole

Przytrzymaj Symbols po lewej stronie lewej spacji. Rząd bazowy wpisuje cyfry.

![L2 · Symbole](../keymap/layer-2.svg)

<a name="layer-3"></a>

### 3 · Funkcje

Przytrzymaj Fn po prawej stronie Enter. W Mouse przytrzymaj M, aby przewijać kulką. Górny rząd wysyła F1–F12.

![L3 · Funkcje](../keymap/layer-3.svg)

<a name="layer-4"></a>

### 4 · Warstwa własna 4

W ZMK Studio przypisz klawisze na wybranej warstwie, a dostępnemu klawiszowi w Base przypisz **Momentary Layer** z jej numerem. Zapisz i przytrzymaj ten klawisz, aby użyć warstwy. W źródle użyj `&mo 4` do `&mo 7`.

![L4 · Warstwa własna 4](../keymap/layer-4.svg)

<a name="layer-5"></a>

### 5 · Warstwa własna 5

Przypisz klawisze i dostęp do warstwy tak jak w [L4](#layer-4).

![L5 · Warstwa własna 5](../keymap/layer-5.svg)

<a name="layer-6"></a>

### 6 · Warstwa własna 6

Przypisz klawisze i dostęp do warstwy tak jak w [L4](#layer-4).

![L6 · Warstwa własna 6](../keymap/layer-6.svg)

<a name="layer-7"></a>

### 7 · Warstwa własna 7

Przypisz klawisze i dostęp do warstwy tak jak w [L4](#layer-4).

![L7 · Warstwa własna 7](../keymap/layer-7.svg)

<a name="combos"></a>

## Kombinacje klawiszy

Domyślnie nie ma przypisanych kombinacji. W DYA Studio otwórz **Keymap → Combos**, wybierz klawisze do równoczesnego naciśnięcia i działanie, a następnie zapisz zmiany. Możesz skonfigurować do **8 kombinacji**.

Skróty Fn działają przez przytrzymanie klawisza warstwy, a następnie naciśnięcie klawisza docelowego. Ruch kulki może także automatycznie włączyć Mouse.

<a name="macros"></a>

## Makra

Domyślnie do klawiszy nie są przypisane makra ani działania zależne od liczby naciśnięć. W widoku **Keymap** w DYA Studio użyj **Macros**, aby utworzyć do **8 sekwencji** działań, oraz **Tapdances**, aby skonfigurować do **16 zestawów** działań zależnych od liczby naciśnięć. Przypisz każde makro lub Tap Dance do klawisza i wybierz **Save**. Do zwykłej zmiany przypisań nadal można używać ZMK Studio.

<a name="other-key-behaviors"></a>

## Pozostałe działania klawiszy

Lewy enkoder przewija w górę lub w dół (obrót zgodny lub przeciwny do ruchu wskazówek zegara) w L0–L2 i reguluje głośność w L3. Naciśnięcie w Base działa jak środkowy przycisk myszy.

Dla `wheel_up` i `wheel_down` pozostaw **Tap Time** na poziomie **5 ms**. Każdy skok enkodera natychmiast wysyła jedno zdarzenie przewijania. Wskazówka DYA dotycząca 16 ms odnosi się do okresowego przewijania lub przesuwania wskaźnika (`&msc` lub `&mmv`). W takim przypadku ustaw czas dłuższy niż okres wyzwalania, na przykład **20 ms** dla okresu **16 ms**.

Natywna rozdzielczość to **798 CPI**. Ochrona pisania trwa 200 ms. Mouse wyłącza się po 1200 ms bez czynności myszy i pozostaje aktywna podczas przeciągania. Tryb precyzyjny przy skali DYA 1/1 odpowiada około 200 DPI. W DYA można regulować wskaźnik, przewijanie i enkoder.

## USB, Bluetooth i Studio

Oba edytory działają bez klawisza odblokowania. Dla połączenia przewodowego z [ZMK Studio](https://zmk.studio/) lub [DYA Studio](https://studio.dya.cormoran.works/) podłącz USB po prawej, wybierz wyjście przez **Fn+X** i wskaż port szeregowy. Nowe rozpoznane połączenie USB ma pierwszeństwo. W trybie bezprzewodowym DYA sparuj komputer, wybierz jego profil, wybierz BLE przez **Fn+C**, otwórz wykrywanie przez **Fn+V** na maksymalnie 60 s i ponów skanowanie. **Fn+Z** usuwa parowanie aktywnego profilu.

## Zasilanie i diody

Na akumulatorze klawiatura przechodzi w stan bezczynności po 30 s, a w głęboki sen po 30 min bezczynności. Gdy obie połowy są uśpione, naciśnij po jednym klawiszu na każdej z nich w dowolnej kolejności. Prawa połowa musi ponownie połączyć się z lewą i z komputerem, aby przekazywać naciśnięcia klawiszy z lewej strony. Pierwsze naciśnięcie może posłużyć tylko do wybudzenia danej połowy. Czerwona dioda pokazuje połączenie po prawej lub niski poziom akumulatora danej połowy. Niebieska pokazuje cykl ładowania.

[Bezprzewodowe Studio](../studio-wireless.md) · [Diody](../led-status.md) · [Zgodność](../hardware.md) · [Weryfikacja](../validation.md) · [Licencje zewnętrzne](../../THIRD_PARTY_NOTICES.md)

Kod projektu jest na licencji [MIT](../../LICENSE). Rejestr weryfikacji zawiera wyniki kompilacji i oczekujące testy na urządzeniu.
