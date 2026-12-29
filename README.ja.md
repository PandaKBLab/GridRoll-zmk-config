# GridRoll

[English](README.md) · [简体中文](README.zh-CN.md) · **日本語** · [Deutsch](README.de.md) · [Français](docs/languages/README.fr.md) · [Español](docs/languages/README.es.md) · [Português (Brasil)](docs/languages/README.pt-BR.md) · [한국어](docs/languages/README.ko.md) · [Italiano](docs/languages/README.it.md) · [Русский](docs/languages/README.ru.md) · [Polski](docs/languages/README.pl.md)

PandaKB GridRoll 用 ZMK ファームウェア。47 キー、左エンコーダー、右 PAW3222 トラックボール、USB/Bluetooth、ZMK Studio/DYA Studio に対応します。**右側が PC、左側が右側に無線接続**します。機器名は **GridRoll**。PCB・回路図・配線・内部回路資料は公開しません。

[既定のキーマップとクイックスタート](#default-keymap)

## 更新

成功した [Actions](https://github.com/PandaKBLab/GridRoll-zmk-config/actions/workflows/build.yml) の **GridRoll-firmware** ZIP には次の 3 ファイルが含まれます。

- `GridRoll-left.uf2`
- `GridRoll-right.uf2`
- `GridRoll-settings-reset.uf2`

左右に対応するファイルを書き込みます。**通常更新で settings-reset を書き込まないでください**。保存設定とペアリングは保持します。[初回導入](docs/first-flash.md)。成果物は 30 日間保存されます。

<a name="default-keymap"></a>

## 既定のキーマップ

<a name="quick-start"></a>

### クイックスタート

| 操作 | 押すキー |
| --- | --- |
| 4 方向の矢印キーを使う | 右側の Enter の隣にある **Fn** を押しながら、右側の **M／,／.／/** を押すと **←／↓／↑／→** を入力できます。 |
| 数字と記号を入力する | 左側の Space の隣にある **Symbols** を押し続けます。ホーム段が **1～0**、上段と 3 段目が記号です。 |
| Bluetooth 機器を切り替える | 右側の **Fn** を押しながら、左側の **A／S／D／F／G** を押してプロファイル **0～4** を選びます。 |
| キーでクリックする | ボールを動かして Mouse に入り、右側の **J** で左クリック、**K** で右クリックします。手動では **Fn** を押しながら左側の **B** を押し、Fn を離します。左側の **Esc** で終了します。 |
| ポインターを精密に動かす | Mouse で左 Space の位置を押しながらボールを動かすと速度が 1/4 になり、離すと元に戻ります。 |
| ボールでスクロールする | Base で右側の **Fn**、または Mouse で右側の **M** を押しながら、ボールを動かします。 |

既定は QWERTY で、レイヤーは 8 つです。L0～L3 は設定済みで、L4～L7 は編集用です。編集用レイヤーのキーとエンコーダーは初期状態で動作しません。

[0 · 基本（QWERTY）](#layer-0) · [1 · マウス](#layer-1) · [2 · 記号](#layer-2) · [3 · 機能](#layer-3) · [4 · カスタムレイヤー 4](#layer-4) · [5 · カスタムレイヤー 5](#layer-5) · [6 · カスタムレイヤー 6](#layer-6) · [7 · カスタムレイヤー 7](#layer-7) · [コンボ](#combos) · [マクロ](#macros) · [その他のキー動作](#other-key-behaviors)

図の通常ラベルは押したときの動作です。`Hold L2/L3` は押している間だけ有効、`Go L0/L1` は押すと切り替え、`TRNS` は次に有効な下位レイヤーの割り当て、`—` は動作なしです。小さい数字は物理位置、円はトラックボールの開口部です。

最下段は Ctrl、Alt、GUI、中クリック、Symbols、**Space**｜**Enter**、Fn、ボール開口、左、下、右。従来の 3 行目右端 Enter は右 Shift です。[全キー値と図](docs/keymap.md)。

保存済み配置は更新しても残ります。新配置を使うには現在の割り当てを記録してから **ZMK Studio のキー配置 Restore Stock Settings** を実行し、保存します。ペアリングの消去は不要です。DYA の回転割当は独立し、L0–L2 ホイール上/下、L3 音量上/下、L4–L7 無動作に変更します。

<a name="layer-0"></a>

### 0 · 基本（QWERTY）

起動時のレイヤーです。左 Space と右 Enter は通常キーです。右側の最下段に左・下・右の矢印があります。

![L0 · 基本（QWERTY）](docs/keymap/layer-0.svg)

<a name="layer-1"></a>

### 1 · マウス

打鍵保護時間の外でボールを動かすか、Fn を押しながら B を押します。Esc で Base に戻ります。

![L1 · マウス](docs/keymap/layer-1.svg)

<a name="layer-2"></a>

### 2 · 記号

左 Space の左隣にある Symbols を押し続けます。ホーム段で数字を入力します。

![L2 · 記号](docs/keymap/layer-2.svg)

<a name="layer-3"></a>

### 3 · 機能

右 Enter の右隣にある Fn を押し続けます。Mouse では M を押しながらボールを動かしてスクロールできます。最上段は F1～F12 です。

![L3 · 機能](docs/keymap/layer-3.svg)

<a name="layer-4"></a>

### 4 · カスタムレイヤー 4

ZMK Studio でカスタムレイヤーのキーを割り当て、Base の使いやすいキーに対象番号の **Momentary Layer** を設定して保存します。そのキーを押している間、対象レイヤーを使えます。ソースでは `&mo 4`～`&mo 7` を使用できます。

![L4 · カスタムレイヤー 4](docs/keymap/layer-4.svg)

<a name="layer-5"></a>

### 5 · カスタムレイヤー 5

[L4](#layer-4) と同じ手順でキーと切り替えキーを設定します。

![L5 · カスタムレイヤー 5](docs/keymap/layer-5.svg)

<a name="layer-6"></a>

### 6 · カスタムレイヤー 6

[L4](#layer-4) と同じ手順でキーと切り替えキーを設定します。

![L6 · カスタムレイヤー 6](docs/keymap/layer-6.svg)

<a name="layer-7"></a>

### 7 · カスタムレイヤー 7

[L4](#layer-4) と同じ手順でキーと切り替えキーを設定します。

![L7 · カスタムレイヤー 7](docs/keymap/layer-7.svg)

<a name="combos"></a>

## コンボ

既定ではコンボは設定されていません。DYA Studio の **Keymap → Combos** で同時に押すキーと実行する動作を選び、保存します。最大 **8 組**まで設定できます。

Fn ショートカットは、レイヤーキーを押したまま対象キーを押します。ボールを動かして Mouse を自動で有効にすることもできます。

<a name="macros"></a>

## マクロ

既定ではマクロもタップダンスもキーに割り当てられていません。DYA Studio の **Keymap** で、**Macros** には一連の動作を実行するマクロを最大 **8 個**、**Tapdances** にはタップ回数で動作が変わるタップダンスを最大 **16 個**設定できます。作成後にキーに割り当て、**Save** を押します。通常のキー変更には引き続き ZMK Studio も使えます。

<a name="other-key-behaviors"></a>

## その他のキー動作

左エンコーダーは L0～L2 で時計回りが上スクロール、反時計回りが下スクロールです。L3 では音量を上げ下げし、Base で押すと中クリックになります。

既定の `wheel_up` と `wheel_down` はエンコーダーを 1 目盛り回すたびにスクロールイベントをすぐに 1 回送るため、**Tap Time** は **5 ms** のままで使えます。DYA の 16 ms という注意は、周期的なスクロールやポインター移動（`&msc`、`&mmv`）に関するものです。これらに変更する場合は、実際の動作周期より長く設定します。周期が **16 ms** なら **20 ms** が目安です。

### トラックボール

既定値は承認済みのネイティブ **798 CPI（約 800 DPI）**。DYA 倍率 1/1 なら L1 左 4 行 6 列（Space 位置）を保持して 1/4、約 **200 DPI**、離すと通常速度です。J/K/H は左/右/中クリック、L は戻る、セミコロンは進む、U/I と O/P は縦/横ホイールです。Mouse の M または Base の Fn を保持するとボールでスクロールします。打鍵保護 200ms、終了 1200ms、ドラッグ保護を保持します。

## USB、Bluetooth、Studio

Fn+A/S/D/F/G で BLE プロファイル 0–4、必要な場合だけ Fn+Z で選択中のペアリングを消去します。Fn+X は USB、Fn+C は BLE。PC に USB 認識されると自動で USB を優先し、充電のみでは切り替えません。

**ZMK Studio/DYA Studio は常時ロック解除**で、解除キーや切断時の再ロックは不要です。有線の [ZMK Studio](https://zmk.studio/) または [DYA Studio](https://studio.dya.cormoran.works/) では、右 USB・USB 出力・正しいシリアルポートを選びます。無線は同じ PC とペアリングして BLE 出力にし、**Fn+V** の後に DYA で再スキャンします。

発見ウィンドウは最大 **60 秒**。新しい BLE 接続や USB から BLE への選択でも一度開き、アイドル・USB 出力・切断・期限で追加広告を終了します。通常操作で無限に延長せず、既存 GATT 接続を意図的に切断しません。解除キーではありません。接続済みで広告を止めていた処理を修正し、スキャン応答に Studio UUID を追加します。Windows/ブラウザー実機の接続・保存は未検証です。[詳細](docs/studio-wireless.md)。

## 電力と表示

無操作のまま 30 秒経つとアイドル状態になり、電池駆動時は無操作のまま 30 分経つとディープスリープに入ります。両側がスリープ中なら、左右どちらからでもよいので、それぞれのキーを 1 回ずつ押して復帰させてください。右側が左側とパソコンの両方に再接続すると、左側のキー入力もパソコンに送られます。復帰のために最初に押したキーは入力されないことがあります。ボールやエンコーダーを回してもディープスリープから復帰するとは限りません。USB 給電側は起動を維持します。無線 Studio の変更は睡眠前に保存してください。発見処理は入力を偽装せず、恒久的な広告や追加の電池ポーリングを行いません。

赤 LED は右の主機接続表示と各側の低電池表示、アイドル/睡眠では消灯。青はハードウェアの充電周期表示で、消灯だけでは満充電を保証しません。[LED](docs/led-status.md)。実機の電流・操作感・復帰は検証が必要です。

[保守](docs/maintenance.md) · [検証](docs/validation.md)。依存は固定、独自コードは [MIT](LICENSE)、[第三者ライセンス](THIRD_PARTY_NOTICES.md)。
