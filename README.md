# GridRoll

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Deutsch](README.de.md) · [Français](docs/languages/README.fr.md) · [Español](docs/languages/README.es.md) · [Português (Brasil)](docs/languages/README.pt-BR.md) · [한국어](docs/languages/README.ko.md) · [Italiano](docs/languages/README.it.md) · [Русский](docs/languages/README.ru.md) · [Polski](docs/languages/README.pl.md)

ZMK firmware for PandaKB GridRoll: 47 keys, a left encoder, a right PAW3222 trackball, USB/Bluetooth, ZMK Studio and DYA Studio. The **right half connects to the computer**, the left connects to it wirelessly. Keyboard, USB and Bluetooth name: **GridRoll**.

This repository distributes firmware and user documentation. It does not distribute PCB projects, schematics, routing, netlists or internal circuit documents.

[Default keymap and quick start](#default-keymap)

## Download and update

Open a successful [Build GridRoll firmware](https://github.com/PandaKBLab/GridRoll-zmk-config/actions/workflows/build.yml) run and download the single **GridRoll-firmware** ZIP. It contains exactly:

- **GridRoll-left.uf2**

- **GridRoll-right.uf2**

- **GridRoll-settings-reset.uf2**

Flash each application to its matching half. **Do not flash settings-reset for a normal update**: it clears settings and pairing. First installation uses the separate [bootloader procedure](docs/first-flash.md). Artifacts remain available for 30 days. A build pass is software validation, not a physical device test.

## Default keymap

### Quick start

| To do this | Press these keys |
| --- | --- |
| Use all four arrow keys | Hold **Fn** (right half, beside Enter) and tap **M / , / . / /** on the right half for **← / ↓ / ↑ / →**. |
| Type numbers and symbols | Hold **Symbols** (left half, beside Space). Numbers **1–0** are on the home row. Punctuation and other symbols fill the top and third rows. |
| Switch Bluetooth devices | Hold **Fn** and tap **A / S / D / F / G** on the left half to select profiles **0–4**. |
| Click with the keyboard | Move the ball to enter Mouse, then tap **J** on the right half for left click or **K** for right click. For manual Mouse, hold **Fn**, tap left **B**, then release Fn. Tap left **Esc** to exit. |
| Move the pointer precisely | In Mouse, hold the left **Space** position while moving the ball for one-quarter speed. Release it to resume normal speed. |
| Scroll with the trackball | Hold right **Fn** in Base or right **M** in Mouse while moving the ball. |

GridRoll starts in QWERTY and exposes eight layers. L0–L3 have default bindings. L4–L7 are editable layers with no default key or encoder action.

[0 · Base (QWERTY)](#layer-0) · [1 · Mouse](#layer-1) · [2 · Symbols](#layer-2) · [3 · Function](#layer-3) · [4 · Custom layer 4](#layer-4) · [5 · Custom layer 5](#layer-5) · [6 · Custom layer 6](#layer-6) · [7 · Custom layer 7](#layer-7) · [Combos](#combos) · [Macros](#macros) · [Other key behaviors](#other-key-behaviors)

In the diagrams, a plain label is the action on press, `Hold L2/L3` activates that layer while held, `Go L0/L1` switches layers on press, `TRNS` uses the binding from the next active lower layer, and `—` means no action. Small numbers mark physical positions. The circle marks the trackball opening.

The third row ends in right Shift. See [all 376 exact bindings](docs/keymap.md).

**Saved layouts override source defaults.** To adopt this four-layer arrangement, record your current bindings, use **ZMK Studio's keymap Restore Stock Settings**, and save. This does not require a pairing reset. DYA encoder overrides are separate: set L0–L2 to wheel up/down, L3 to volume up/down, L4–L7 to no action. Preserve your other DYA parameters.

<a name="layer-0"></a>

### 0 · Base (QWERTY)

Active at startup. Left Space and right Enter are ordinary keys. The bottom-right three arrow keys are Left, Down and Right.

![L0 · Base (QWERTY)](docs/keymap/layer-0.svg)

<a name="layer-1"></a>

### 1 · Mouse

Move the ball outside the typing guard, or hold Fn and tap B for manual access. Tap Esc to return to Base.

![L1 · Mouse](docs/keymap/layer-1.svg)

<a name="layer-2"></a>

### 2 · Symbols

Hold Symbols, immediately left of the left Space key. Numbers are on the home row.

![L2 · Symbols](docs/keymap/layer-2.svg)

<a name="layer-3"></a>

### 3 · Function

Hold Fn, immediately right of the right Enter key. In Mouse, hold M to enter Function and scroll with the ball. The top row sends F1–F12.

![L3 · Function](docs/keymap/layer-3.svg)

<a name="layer-4"></a>

### 4 · Custom layer 4

In ZMK Studio, select a custom layer, assign its keys, and put a **Momentary Layer** binding for its number on an accessible Base key. Save, then hold the assigned key to use the layer. In source, use `&mo 4` through `&mo 7` from an accessible layer.

![L4 · Custom layer 4](docs/keymap/layer-4.svg)

<a name="layer-5"></a>

### 5 · Custom layer 5

Assign keys and a layer trigger as described for [L4](#layer-4).

![L5 · Custom layer 5](docs/keymap/layer-5.svg)

<a name="layer-6"></a>

### 6 · Custom layer 6

Assign keys and a layer trigger as described for [L4](#layer-4).

![L6 · Custom layer 6](docs/keymap/layer-6.svg)

<a name="layer-7"></a>

### 7 · Custom layer 7

Assign keys and a layer trigger as described for [L4](#layer-4).

![L7 · Custom layer 7](docs/keymap/layer-7.svg)

## Combos

No combos are active by default. In DYA Studio, open **Keymap → Combos**, select the keys to press together, choose an action and save. You can configure up to **8 combos**.

Fn shortcuts work by holding a layer key and then pressing the target key. Trackball movement can also activate Mouse automatically.

## Macros

The default layout has no macro or tap dance assigned. In DYA Studio’s **Keymap**, use **Macros** for up to **8** action sequences and **Tapdances** for up to **16** behaviors that vary by tap count. Assign each new macro or tap dance to a key, then select **Save**. Standard ZMK Studio remains available for key remapping.

## Other key behaviors

On the left encoder, clockwise scrolls up and counterclockwise scrolls down in L0–L2. In L3, those directions raise and lower the volume. Pressing it in Base sends a middle click.

Keep the encoder’s **Tap Time** at **5 ms** for `wheel_up` and `wheel_down`. Each step sends one scroll event immediately. DYA’s 16 ms hint applies to periodic scrolling or pointer movement (`&msc` or `&mmv`). If you switch to those, use a tap time longer than the trigger period, for example **20 ms** for a **16 ms** period.

### Trackball and mouse controls

Native **798 CPI, about 800 DPI**, is the closest 38-CPI sensor step approved for this keyboard; no extra correction is applied. With DYA mouse scaling 1/1, holding **L1 left row 4 / column 6 (left Space position)** gives one quarter speed, about **200 effective DPI**; release restores normal speed. DYA speed settings remain effective.

Mouse: **J left, K right, H middle click; L Back, semicolon Forward; U/I wheel up/down, O/P horizontal wheel**. Hold **M** in Mouse, or hold Fn from Base, for ball scrolling through the separate DYA scroll processor. Base letters remain letters.

First valid ball movement enables Mouse outside a **200 ms typing guard**. Mouse exits **1200 ms** after the last pointer/wheel/button activity; held mouse/modifier/precision keys protect dragging. Ordinary transparent typing exits; Esc returns to Base. Fn+B enters a manual Mouse layer which Esc leaves. No idle polling is added. Keep DYA mouse Temp-layer enabled / target 1 / guard 200 / expiry 1200 when adopting these defaults.

## USB, Bluetooth and both Studios

Pair the computer with **GridRoll on the right half**. Fn+A/S/D/F/G select host profiles 0–4. Fn+Z clears only the selected profile when a new pairing is wanted. Normal updates keep bonds.

New computer USB enumeration prefers USB automatically; a charge-only cable does not force it. **Fn+X selects USB, Fn+C selects BLE**. Manual BLE remains selected until the next USB connection; unplugging falls back to a connected host.

**ZMK Studio and DYA Studio remain unlocked**: no edit-unlock key, idle relocking or disconnect relocking. Browser connection authorization is still selected by the user. For wired settings in [ZMK Studio](https://zmk.studio/) or [DYA Studio](https://studio.dya.cormoran.works/), connect right USB, select USB output and its serial port; close other pages using the same port.

For **wireless DYA/Studio** on the currently paired computer: select BLE output (**Fn+C**), press **Fn+V**, then rescan/connect in DYA's Bluetooth picker. The discovery window lasts at most **60 seconds**, and closes earlier on keyboard idle, USB output or disconnection. A new BLE host connection or selection from USB also opens a window. Ordinary input does not endlessly renew it. Closing the advertising window does not deliberately disconnect an established settings session. This key opens discovery; it does not unlock editing.

The previous firmware stopped advertising once the host connected, which can hide a working keyboard from the browser picker. The update adds bounded connected-host discovery plus the Studio service UUID in scan response, while retaining normal keyboard/battery/name discovery. Actual Windows/browser GATT connection and saved-setting behavior still require device verification. See [wireless settings steps and limits](docs/studio-wireless.md).

DYA supports mouse/scroll and per-layer encoder settings. CI checks the pinned extension protocols and compiled unlocked transports. Sensor imaging is not supported.

## LEDs, power and wake

Right red: waiting 100 ms/2 s for at most 30 s; connected on 2 s, then off. Each half's own estimated battery ≤15% gives 100 ms/30 s, clearing at ≥20%; USB suppresses it. Idle/sleep turns red off. Blue remains a hardware charging-cycle indication and does not uniquely prove full charge. See [LED policy](docs/led-status.md).

Battery sampling uses the native single sampler every 60 s while active, stops in idle, and refreshes after wake. The keyboard idles after **30 s** without input and enters deep sleep after **30 min** of inactivity on battery. If both halves are asleep, press a key on each half in either order. The right half must reconnect to the left half and the computer before it can forward left-hand input. The keypress used to wake a half may not register. Moving the ball or turning the encoder may not wake a sleeping half. USB-powered halves remain awake. Save wireless Studio edits before timed battery sleep.

The discovery window creates no artificial activity to defeat sleep. Normal connected use is not permanently advertising for Studio. Existing motion interrupts, 8 ms BLE motion batching, USB immediate output and the requested 7.5 ms host interval remain; the host negotiates actual radio timing. Current and wake reliability need physical testing.

[Maintenance](docs/maintenance.md) · [Firmware compatibility](docs/hardware.md) · [Validation](docs/validation.md). Dependencies stay pinned. Original code is [MIT](LICENSE); see [third-party notices](THIRD_PARTY_NOTICES.md).
