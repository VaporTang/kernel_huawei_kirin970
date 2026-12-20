# Miku Kernel · 麒麟 970 Snow

[English](README.md) · [自动构建记录](https://github.com/VaporTang/kernel_huawei_kirin970/actions/workflows/snow.yml) · [原版 v2.0](https://github.com/xiaoleGun/kernel_huawei_kirin970/releases/tag/v2.0)

本项目从 [xiaoleGun 的 Snow 分支](https://github.com/xiaoleGun/kernel_huawei_kirin970/tree/577503531aa9a10660604c58ca2199ce3946c3d4) 继续维护 Linux 4.9.200，属于非官方社区分支。首个目标设备为使用 Android 9 vendor 的华为 P20 Pro（CLT-AL00）。现阶段优先解决构建可靠性与 USB FunctionFS 问题。

**实验阶段，尚未上机启动。** 自动检查覆盖编译和部分代码行为。ADB、相机、充电和实际硬件兼容性仍待验证。此分支没有新增充电策略或 Root 集成。请勿将 CI 产物直接刷入手机。

## 相对 v2.0 的改动

- 合入 [ZYT Studio 的 FunctionFS 修复](https://github.com/zytstudio/kernel_huawei_kirin970/commit/b3be056a44c92bee54ed0f168f6a7382fd40955a)。同步读写使用端点完成状态，解决 USB 枚举后特定路径的 ADB 通信异常。数据线故障和电脑无法枚举设备需要单独排查。
- 移植 Subham Nayak 的 [Python 3 解析器](https://github.com/subhu2008/android_kernel_hw_kirin970/commit/3e0697381e292ba1a21b333cbd1ec39ce7ac4418)、[图生成器](https://github.com/subhu2008/android_kernel_hw_kirin970/commit/46d9c5e16871ceafd3318906134887f0a3702ca5) 与 [DFA 状态比较](https://github.com/subhu2008/android_kernel_hw_kirin970/commit/710a4a8d5d443d2ead05b9f1ceff52efcb85cbb4)修复，去除 CFC 生成器对 Python 2 的依赖。
- Kbuild 在生成成功且文件非空后才替换 CFC 源文件。[回归检查](ci/check-cfc.py)以 Python 2.7.18 干净构建的 v2.0 源码为参照，允许等价重编号，核对 13 个事件、11 个状态和 143 条转换。

## 本地构建

推荐 Ubuntu 24.04 x86-64 和区分大小写的文件系统。源码自带 Android GCC 4.9.x 交叉编译器，其包装脚本依赖 python-is-python3 提供的 /usr/bin/python。做对照实验时请使用干净的源码目录。

```bash
sudo apt-get update
sudo apt-get install -y bc bison build-essential cpio flex git libelf-dev libssl-dev python3 python-is-python3 zlib1g-dev
git clone --depth 1 --branch snow https://github.com/VaporTang/kernel_huawei_kirin970.git
cd kernel_huawei_kirin970
JOBS=4 bash ci/build-snow.sh
(cd out/snow && sha256sum -c SHA256SUMS)
```

[构建脚本](ci/build-snow.sh) 使用 merge_kirin970_defconfig，添加 +community 版本后缀，并检查 CFC、FunctionFS 和 gzip 完整性。构建时间默认取提交时间，可通过 SOURCE_DATE_EPOCH 指定。若旧构建遗留空的 cfc_data.c，请换用干净输出目录。

[GitHub Actions](.github/workflows/snow.yml) 在推送到 snow、向 snow 提交 PR 或手动触发时运行。推送和手动构建成功后保留 Image.gz、kernel.config、kernel.release 和 SHA256SUMS 共 14 天。Image.gz 仅含压缩的 ARM64 内核，缺少 Android 启动头。流程不会自动发布版本或部署。

## 参与维护

贡献请面向 snow 分支，说明基础提交、配置、机型、vendor 版本、预期行为、实际结果及脱敏日志。请区分编译通过和实机验证。请勿上传设备标识、签名密钥、分区备份或专有固件。保留原作者署名，提交前审查 AI 辅助生成的改动。

感谢 xiaoleGun、华为、Linux 贡献者与麒麟社区。许可见 [COPYING](COPYING) 和各文件声明，附带工具遵循各自许可。另见 [Linux 原始说明](README)。
