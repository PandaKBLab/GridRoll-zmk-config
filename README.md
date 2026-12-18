# GridRoll 工厂首刷测试分支 · SWD only

> [!WARNING]
> **普通用户请回到 [main](https://github.com/PandaKBLab/GridRoll-zmk-config/tree/main)，下载 [GridRoll-firmware](https://github.com/PandaKBLab/GridRoll-zmk-config/actions/workflows/build.yml?query=branch%3Amain)。**
> 本分支只提供空白主控的 SWD 首刷 HEX。这里没有键盘升级用的 UF2。
>
> **For keyboard updates, use [main](https://github.com/PandaKBLab/GridRoll-zmk-config/tree/main).** This branch builds the SWD bootstrap for blank GridRoll test boards only.

## 构建和下载

- 推送到 `factory/bootloader` 自动运行[首刷构建](https://github.com/PandaKBLab/GridRoll-zmk-config/actions?query=branch%3Afactory%2Fbootloader)。
- 需要重新编译时，打开 [Build GridRoll firmware](https://github.com/PandaKBLab/GridRoll-zmk-config/actions/workflows/build.yml)，点 **Run workflow**，在分支下拉框选 **factory/bootloader** 并启动。保持默认 main 会构建客户用 UF2。
- 在运行标题标有 **FACTORY TEST** 的成功记录里下载 **GridRoll-FACTORY-TEST-SWD-ONLY-NO-UF2**。保留 7 天。公开仓库的产物可供有读取权限的登录用户下载。
- 解压后先读 `READ-ME-FIRST.txt`。用 `SHA256SUMS.txt` 校验文件，`build.json` 记录提交、工具链和上游版本。包内只有一份可烧录文件 `SWD-ONLY/GridRoll-first-flash.hex`。

## 适用硬件

标准 GridRoll，E73-2G4M08S1C（nRF52840），左右手共用。禁止用于 GridRollDG、nRF52832 或其他开发板。先用 SWD 安装首刷镜像，再逐侧安装 main 的应用。左侧为旋钮，右侧为轨迹球。详见[首次烧录与恢复](docs/first-flash.md)。

当前 [1209:0001](https://pid.codes/1209/0001/) 和 [1209:0002](https://pid.codes/1209/0002/) 只供内部测试。量产和交付前须更换 USB 标识并实测。构建成功只表示通过了文件和地址校验。

维护时请保留本分支独立的工作流，勿将其合入 main。客户固件和说明在 [main](https://github.com/PandaKBLab/GridRoll-zmk-config/tree/main) 维护。
