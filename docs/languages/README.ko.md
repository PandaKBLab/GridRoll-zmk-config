# GridRoll

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](../../README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · **한국어** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Polski](README.pl.md)

47키 PandaKB GridRoll용 ZMK 펌웨어입니다. 왼쪽 인코더, 오른쪽 PAW3222 트랙볼, USB와 Bluetooth를 지원합니다. **오른쪽이 GridRoll이라는 이름으로 컴퓨터에 연결되며 왼쪽은 오른쪽에 무선으로 연결됩니다.** 이 저장소에서는 펌웨어와 사용 문서를 제공합니다.

[기본 키맵과 빠른 시작](#default-keymap)

## 다운로드 및 업데이트

[GitHub Actions](https://github.com/PandaKBLab/GridRoll-zmk-config/actions/workflows/build.yml)에서 성공한 실행을 열고 **GridRoll-firmware** ZIP 하나를 받으세요. UF2 파일 세 개가 들어 있습니다.

- `GridRoll-left.uf2`
- `GridRoll-right.uf2`
- `GridRoll-settings-reset.uf2`

왼쪽과 오른쪽에 각각 해당 파일을 설치하세요. **settings-reset은 설정과 페어링을 지워야 할 때만 사용하세요.** 일반 업데이트는 기존 설정을 유지합니다. 새 E73/nRF52840 모듈은 [최초 설치 절차](../first-flash.md)를 따르세요. 빌드 파일은 30일간 보관됩니다.

<a name="default-keymap"></a>

## 기본 키맵

<a name="quick-start"></a>

### 빠른 시작

| 하려는 작업 | 누를 키 |
| --- | --- |
| 네 방향 화살표 사용 | 오른쪽 Enter 옆의 **Fn**을 누른 채 오른쪽의 **M / , / . / /**를 누르면 **← / ↓ / ↑ / →**가 입력됩니다. |
| 숫자 및 기호 입력 | 왼쪽 Space 옆의 **Symbols**를 누르고 있으세요. 기본 행에는 숫자 **1–0**, 맨 위와 세 번째 행에는 기호가 있습니다. |
| Bluetooth 기기 전환 | 오른쪽 **Fn**을 누른 채 왼쪽 **A / S / D / F / G**를 눌러 프로필 **0–4**를 선택하세요. |
| 키로 클릭 | 볼을 움직여 Mouse에 들어간 후 오른쪽 **J**로 왼쪽 클릭, **K**로 오른쪽 클릭을 합니다. 수동으로 열려면 **Fn**을 누른 채 왼쪽 **B**를 누르고 Fn을 놓으세요. 왼쪽 **Esc**로 나갑니다. |
| 포인터 정밀 이동 | Mouse에서 왼쪽 Space 위치의 키를 누른 채 볼을 움직이면 속도가 1/4로 줄어듭니다. 키를 놓으면 원래 속도로 돌아갑니다. |
| 트랙볼로 스크롤 | Base에서 오른쪽 **Fn**, 또는 Mouse에서 오른쪽 **M**을 누른 채 볼을 움직이세요. |

기본 배열은 QWERTY이며 레이어는 8개입니다. L0–L3에는 기본 기능이 설정되어 있습니다. L4–L7은 편집용이며 기본 상태에서 키와 인코더에 동작이 없습니다.

[0 · 기본 (QWERTY)](#layer-0) · [1 · 마우스](#layer-1) · [2 · 기호](#layer-2) · [3 · 기능](#layer-3) · [4 · 사용자 레이어 4](#layer-4) · [5 · 사용자 레이어 5](#layer-5) · [6 · 사용자 레이어 6](#layer-6) · [7 · 사용자 레이어 7](#layer-7) · [동시 입력 조합](#combos) · [매크로](#macros) · [기타 키 동작](#other-key-behaviors)

일반 표시는 키를 눌렀을 때의 동작입니다. `Hold L2/L3`는 누르는 동안 레이어를 활성화하고, `Go L0/L1`은 누르면 레이어를 전환합니다. `TRNS`는 다음으로 낮은 활성 레이어의 할당을 사용하며 `—`는 동작 없음입니다. 작은 숫자는 물리적 키 위치, 원은 트랙볼 자리입니다.

[전체 키 할당](../keymap.md)

저장된 키맵이 펌웨어 기본값보다 우선합니다. 기본값으로 돌아가려면 먼저 기존 키 할당을 기록한 후 ZMK Studio의 키맵 **Restore Stock Settings**를 실행하고 저장하세요. 페어링은 유지됩니다. DYA의 인코더 설정은 별도로 관리합니다. 기본값은 L0–L2에서 스크롤, L3에서 음량 조절, L4–L7에서 동작 없음입니다.

<a name="layer-0"></a>

### 0 · 기본 (QWERTY)

전원을 켜면 활성화됩니다. 왼쪽 Space와 오른쪽 Enter는 일반 키입니다. 오른쪽 맨 아래 행에 왼쪽, 아래쪽, 오른쪽 화살표가 있습니다.

![L0 · 기본 (QWERTY)](../keymap/layer-0.svg)

<a name="layer-1"></a>

### 1 · 마우스

입력 보호 시간이 지난 후 볼을 움직이거나 Fn을 누른 채 B를 누르세요. Esc를 누르면 Base로 돌아갑니다.

![L1 · 마우스](../keymap/layer-1.svg)

<a name="layer-2"></a>

### 2 · 기호

왼쪽 Space 바로 왼쪽에 있는 Symbols를 누르고 있으세요. 기본 행에서 숫자를 입력합니다.

![L2 · 기호](../keymap/layer-2.svg)

<a name="layer-3"></a>

### 3 · 기능

오른쪽 Enter 바로 오른쪽에 있는 Fn을 누르고 있으세요. Mouse에서 M을 누른 채 볼을 움직이면 스크롤합니다. 맨 위 행은 F1–F12입니다.

![L3 · 기능](../keymap/layer-3.svg)

<a name="layer-4"></a>

### 4 · 사용자 레이어 4

ZMK Studio에서 사용자 레이어의 키를 설정하고, Base에서 누르기 쉬운 키에 해당 번호의 **Momentary Layer**를 할당하세요. 저장 후 그 키를 누르고 있으면 해당 레이어를 사용할 수 있습니다. 소스에서는 `&mo 4`부터 `&mo 7`까지 사용할 수 있습니다.

![L4 · 사용자 레이어 4](../keymap/layer-4.svg)

<a name="layer-5"></a>

### 5 · 사용자 레이어 5

[L4](#layer-4)와 같은 방법으로 키와 레이어 진입 키를 설정하세요.

![L5 · 사용자 레이어 5](../keymap/layer-5.svg)

<a name="layer-6"></a>

### 6 · 사용자 레이어 6

[L4](#layer-4)와 같은 방법으로 키와 레이어 진입 키를 설정하세요.

![L6 · 사용자 레이어 6](../keymap/layer-6.svg)

<a name="layer-7"></a>

### 7 · 사용자 레이어 7

[L4](#layer-4)와 같은 방법으로 키와 레이어 진입 키를 설정하세요.

![L7 · 사용자 레이어 7](../keymap/layer-7.svg)

<a name="combos"></a>

## 동시 입력 조합

기본으로 설정된 콤보는 없습니다. DYA Studio의 **Keymap → Combos**에서 동시에 누를 키와 실행할 동작을 선택하고 저장하세요. 콤보는 최대 **8개**까지 설정할 수 있습니다.

Fn 단축키는 레이어 키를 누른 채 대상 키를 누릅니다. 볼을 움직여 Mouse에 자동으로 진입할 수도 있습니다.

<a name="macros"></a>

## 매크로

기본 키맵에는 매크로나 탭 댄스가 지정되어 있지 않습니다. DYA Studio의 **Keymap**에서 **Macros**를 열면 연속 동작을 실행하는 매크로를 최대 **8개**, **Tapdances**를 열면 누른 횟수에 따라 동작이 달라지는 탭 댄스를 최대 **16개**까지 만들 수 있습니다. 만든 매크로나 탭 댄스를 키에 지정한 후 **Save**를 누르세요. 일반 키 변경에는 ZMK Studio도 계속 사용할 수 있습니다.

<a name="other-key-behaviors"></a>

## 기타 키 동작

왼쪽 인코더를 시계 또는 반시계 방향으로 돌리면 L0–L2에서 위 또는 아래로 스크롤하고 L3에서 음량을 조절합니다. Base에서 인코더를 누르면 가운데 클릭입니다.

기본 동작인 `wheel_up`과 `wheel_down`은 인코더를 한 칸 돌릴 때마다 스크롤 이벤트를 즉시 한 번 전송하므로 **Tap Time**은 **5 ms**로 두세요. DYA의 16 ms 안내는 주기적으로 스크롤하거나 포인터를 이동하는 동작(`&msc` 또는 `&mmv`)에 적용됩니다. 이 동작으로 바꾸면 실제 실행 주기보다 길게 설정하세요. 예를 들어 주기가 **16 ms**이면 **20 ms**로 설정할 수 있습니다.

트랙볼 기본 해상도는 **798 CPI**입니다. 입력 보호 시간은 200 ms이며 Mouse는 마우스 동작이 1200 ms 동안 없으면 해제됩니다. 드래그 중에는 유지됩니다. DYA 배율 1/1에서 정밀 이동은 약 200 DPI에 해당합니다. DYA에서 포인터, 스크롤 및 인코더를 조절할 수 있습니다.

## USB, Bluetooth 및 Studio

두 편집기 모두 잠금 해제 키 없이 사용할 수 있습니다. 유선 [ZMK Studio](https://zmk.studio/) 또는 [DYA Studio](https://studio.dya.cormoran.works/)를 사용하려면 오른쪽 USB를 연결하고 **Fn+X**로 USB 출력을 선택한 후 해당 직렬 포트를 고르세요. 컴퓨터가 새 USB 연결을 인식하면 USB가 우선합니다. 무선 DYA는 컴퓨터를 페어링하고 해당 프로필을 선택한 후 **Fn+C**로 BLE 출력을 선택하고 **Fn+V**로 최대 60초간 검색을 허용한 뒤 다시 검색하세요. **Fn+Z**는 현재 프로필의 페어링을 지웁니다.

## 전원 및 표시등

배터리 사용 중 입력이 없으면 30초 후 유휴 상태로, 30분 후 깊은 절전 상태로 전환됩니다. 양쪽 모두 절전 상태라면 순서에 상관없이 양쪽에서 키를 한 번씩 눌러 깨우세요. 오른쪽 키보드가 왼쪽 키보드 및 컴퓨터와 다시 연결되어야 왼쪽 키 입력이 컴퓨터로 전달됩니다. 절전 해제를 위해 처음 누른 키는 입력으로 인식되지 않을 수 있습니다. 빨간색은 오른쪽에서 연결 상태를, 양쪽에서 각자의 배터리 부족을 표시합니다. 파란색은 충전 주기를 표시합니다.

[무선 Studio](../studio-wireless.md) · [표시등](../led-status.md) · [호환성](../hardware.md) · [검증 기록](../validation.md) · [라이선스 고지](../../THIRD_PARTY_NOTICES.md)

자체 코드는 [MIT](../../LICENSE) 라이선스를 따릅니다. 검증 기록에는 빌드 결과와 남은 실기기 테스트가 정리되어 있습니다.
