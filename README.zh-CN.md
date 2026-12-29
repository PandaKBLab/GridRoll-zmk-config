# GridRoll

[English](README.md) · **简体中文** · [日本語](README.ja.md) · [Deutsch](README.de.md) · [Français](docs/languages/README.fr.md) · [Español](docs/languages/README.es.md) · [Português (Brasil)](docs/languages/README.pt-BR.md) · [한국어](docs/languages/README.ko.md) · [Italiano](docs/languages/README.it.md) · [Русский](docs/languages/README.ru.md) · [Polski](docs/languages/README.pl.md)

PandaKB GridRoll 的 ZMK 固件：47 键、左旋钮、右 PAW3222 轨迹球，支持 USB／蓝牙、ZMK Studio 和 DYA Studio。**右侧连接电脑，左侧无线连接右侧**；设备名称均为 **GridRoll**。本仓库仅含固件与使用文档，不分发 PCB、原理图、布线或内部电路资料。

[默认键位与快速上手](#default-keymap)

## 下载与更新

在 [Actions](https://github.com/PandaKBLab/GridRoll-zmk-config/actions/workflows/build.yml) 选择成功运行，只下载一个 **GridRoll-firmware** ZIP，包内仅：

- GridRoll-left.uf2

- GridRoll-right.uf2

- GridRoll-settings-reset.uf2

分别烧录对应侧正常固件。**普通更新不要刷 reset**，它会清除设置和配对。首次安装参照[启动程序流程](docs/first-flash.md)；产物保留 30 天，编译通过不代表实物验收通过。

<a name="default-keymap"></a>

## 默认键位

<a name="quick-start"></a>

### 快速上手

| 想做什么 | 怎么按 |
| --- | --- |
| 使用四个方向键 | 按住右侧回车旁的 **Fn**，轻按右侧 **M／,／.／/**，分别发送 **←／↓／↑／→**。 |
| 输入数字和符号 | 按住左侧空格旁的 **Symbols**。主行是数字 **1～0**，顶行和第三行是符号。 |
| 切换蓝牙设备 | 按住右侧 **Fn**，轻按左侧 **A／S／D／F／G** 选择主机槽 **0～4**。 |
| 用按键点击鼠标 | 拨球进入鼠标层后，轻按右侧 **J** 左击、**K** 右击。手动进入时按住 **Fn**、轻按左侧 **B** 后松开 Fn。轻按左侧 **Esc** 退出。 |
| 精细移动指针 | 在鼠标层按住左空格位置并拨球，速度降至 1/4，松开恢复。 |
| 用轨迹球滚动 | 在基础层按住右侧 **Fn**，或在鼠标层按住右侧 **M**，同时拨动轨迹球。 |

基础配列是 QWERTY，共八层。L0～L3 有默认键位，L4～L7 可编辑，默认按键和旋钮均无动作。

[0 · 基础层（QWERTY）](#layer-0) · [1 · 鼠标层](#layer-1) · [2 · 符号层](#layer-2) · [3 · 功能层](#layer-3) · [4 · 自定义层 4](#layer-4) · [5 · 自定义层 5](#layer-5) · [6 · 自定义层 6](#layer-6) · [7 · 自定义层 7](#layer-7) · [组合键](#combos) · [宏](#macros) · [其他按键行为](#other-key-behaviors)

图中普通标签表示按下时的动作。`Hold L2/L3` 表示按住期间启用该层，`Go L0/L1` 表示按下切层，`TRNS` 表示透传到下一个有效的下层键位，`—` 表示无动作。小字数字是物理键位序号，圆形为轨迹球开口。

基础层底行：Ctrl、Alt、GUI、旋钮中键、Symbols、**空格**｜**回车**、Fn、轨迹球开口、左、下、右。原第三行右端回车改为右 Shift。[查看全部键值与八张键位图](docs/keymap.md)。

**保存过的 Studio 布局不会被刷机覆盖。** 采用这次四层布局前，先记录现有键位，再在 **ZMK Studio 恢复默认键位并保存**，不用清除配对。DYA 旋钮参数独立保存：L0～L2 设为上下滚轮，L3 音量加减，L4～L7 无动作；其余参数按需保留。

<a name="layer-0"></a>

### 0 · 基础层（QWERTY）

上电时启用。左空格和右回车均是普通按键，右侧底行有左、下、右三个方向键。

![L0 · 基础层（QWERTY）](docs/keymap/layer-0.svg)

<a name="layer-1"></a>

### 1 · 鼠标层

在打字保护期外拨球，或按住 Fn 并轻按 B 手动进入。轻按 Esc 回基础层。

![L1 · 鼠标层](docs/keymap/layer-1.svg)

<a name="layer-2"></a>

### 2 · 符号层

按住左空格左侧的 Symbols。主行输入数字。

![L2 · 符号层](docs/keymap/layer-2.svg)

<a name="layer-3"></a>

### 3 · 功能层

按住右回车右侧的 Fn。在鼠标层也可按住 M 进入该层并拨球滚动。顶行发送 F1～F12。

![L3 · 功能层](docs/keymap/layer-3.svg)

<a name="layer-4"></a>

### 4 · 自定义层 4

在 ZMK Studio 选择自定义层并分配键位，再给基础层上容易够到的键绑定对应层号的 **Momentary Layer**。保存后按住该键即可使用该层。修改源码时，可在可达层使用 `&mo 4` 到 `&mo 7`。

![L4 · 自定义层 4](docs/keymap/layer-4.svg)

<a name="layer-5"></a>

### 5 · 自定义层 5

按 [L4](#layer-4) 的方法分配键位和进入键。

![L5 · 自定义层 5](docs/keymap/layer-5.svg)

<a name="layer-6"></a>

### 6 · 自定义层 6

按 [L4](#layer-4) 的方法分配键位和进入键。

![L6 · 自定义层 6](docs/keymap/layer-6.svg)

<a name="layer-7"></a>

### 7 · 自定义层 7

按 [L4](#layer-4) 的方法分配键位和进入键。

![L7 · 自定义层 7](docs/keymap/layer-7.svg)

<a name="combos"></a>

## 组合键

默认键位没有预设组合键。打开 DYA Studio 的 **Keymap → Combos**，选择要同时按下的键和触发动作，保存即可。最多可设置 **8 组组合键**。

Fn 快捷键通过按住层键、再轻按目标键来执行。拨球也可自动启用鼠标层。

<a name="macros"></a>

## 宏

默认键位没有预设宏或踢踏舞。在 DYA Studio 的 **Keymap** 页面，可在 **Macros** 中编排最多 **8 个宏**，在 **Tapdances** 中设置最多 **16 个踢踏舞**，让同一按键根据连按次数触发不同动作。创建后，将宏或踢踏舞分配到键位，再点 **Save**。普通改键仍可使用 ZMK Studio。

<a name="other-key-behaviors"></a>

## 其他按键行为

左旋钮在 L0～L2 顺时针上滚、逆时针下滚，在 L3 调高／调低音量。基础层按下旋钮发送鼠标中键。

旋钮默认绑定 `wheel_up` 和 `wheel_down`，每转一格立即发送一次滚动事件，**Tap Time** 保持 **5 ms** 即可。DYA 的 16 ms 提示适用于周期性滚动或鼠标移动（`&msc` 或 `&mmv`）。改用这些动作时，Tap Time 需大于实际触发周期，例如周期为 **16 ms** 时可设为 **20 ms**。

### 轨迹球

默认采用已确认的原生 **798 CPI，约 800 DPI**，不做额外补偿。DYA 正常倍率为 1/1 时，L1 **左手第 4 行第 6 列（左空格位置）**按住为 1/4 速度，等效约 **200 DPI**，松开恢复。自定义 DYA 倍率会改变等效速度。

J 左键、K 右键、H 中键、L 后退、分号前进；U/I 上下滚轮、O/P 横向滚轮。**L1 按住 M** 或基础层按住 Fn 时，轨迹球通过独立 scroll 处理器滚动。

有效拨球在 **200ms 打字保护**之外进入 Mouse；停止鼠标操作 **1200ms** 后退出，拖拽／修饰键／精细键按住时不超时；普通透明打字键退出，Esc 回基础层。Fn+B 的手动 Mouse 由 Esc 退出。保留 DYA mouse 临时层启用、目标 1、保护 200、退出 1200；不新增空闲轮询。

## 有线、蓝牙与 Studio

与右侧 GridRoll 配对。Fn+A/S/D/F/G 选择主机槽 0～4；需要重配当前槽时才用 Fn+Z。**Fn+X 选有线，Fn+C 选蓝牙**。USB 被电脑识别后自动优先有线，充电器不强制切换；手动蓝牙保持到下一次 USB 接入，拔线回退已连接蓝牙。

**两种 Studio 始终免解锁**，空闲／断连不重新上锁；浏览器串口或蓝牙授权仍需由用户选择。通过 [ZMK Studio](https://zmk.studio/) 或 [DYA Studio](https://studio.dya.cormoran.works/) 有线设置时，连接右侧 USB、选 USB 输出及对应串口，关闭占用同一串口的其他网页。

无线 DYA 设置：先配对到当前电脑并选择蓝牙输出（Fn+C），按 **Fn+V** 开放最长 **60s** 的发现窗口，再点 DYA 蓝牙连接并重新扫描。主机新连接或从 USB 选到 BLE 也会开放一次。空闲、USB 输出、断开或到期关闭额外广播；普通操作不会反复续期，结束广播不主动断开已建立的设置会话。**这是发现键，不是解锁键。**

旧固件连接电脑后停止广播，会让正常打字的键盘在网页设备选择框中消失。本次增加限时已连接广播与 Studio UUID 扫描响应。Windows／浏览器实际连接和保存仍需实机验证，不能以编译通过代替。[无线步骤与限制](docs/studio-wireless.md)。DYA mouse／scroll、逐层旋钮与标准 Studio 键位编辑保留，CI 检查固定版本的扩展协议。暂不支持传感器图像功能。

## 指示灯、省电与唤醒

右红灯：等待连接 100ms/2s、最多 30s，成功亮 2s 后灭；各侧自身低电 ≤15% 时 100ms/30s、≥20% 解除，USB 抑制低电提示，空闲／休眠红灯关闭。蓝灯保持硬件充电周期指示，灭灯不能唯一证明充满。[详细规则](docs/led-status.md)。

原生电池采样活动时每 60s 一次，空闲停止、唤醒后刷新。无操作 **30 秒**后进入空闲，电池供电时无操作 **30 分钟**后进入深睡。两侧都深睡时，左右各按一次键即可唤醒，先按哪侧都可以。右侧主手恢复与左侧和电脑的连接后，才能转发左侧按键。用于唤醒的首次按键可能不会传到电脑。拨球或转动旋钮不一定能从深睡中唤醒键盘。USB 供电侧保持唤醒，无线设置应在深睡前保存。

发现窗口不伪造输入来阻止休眠，也不持续广播；原有运动中断、BLE 8ms 合并报告及 USB 即时输出保留。实际电流、延迟与唤醒可靠性待测。

[维护](docs/maintenance.md) · [固件兼容](docs/hardware.md) · [验证记录](docs/validation.md)。依赖保持固定，独立代码采用 [MIT](LICENSE) 许可，依赖许可见[第三方声明](THIRD_PARTY_NOTICES.md)。
