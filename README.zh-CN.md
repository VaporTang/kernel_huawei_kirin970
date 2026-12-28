# Miku Kernel · 麒麟 970 Snow

**功能冻结 · Linux 4.9.337**。基于 Snow 4.9.200 的实验移植，实机回归待测。请保留在用内核与恢复镜像，待单独确认后再做硬件测试。详见[冻结范围和移植记录](ci/stable.md)。

[English](README.md) · [自动构建记录](https://github.com/VaporTang/kernel_huawei_kirin970/actions/workflows/snow.yml) · [原版 v2.0](https://github.com/xiaoleGun/kernel_huawei_kirin970/releases/tag/v2.0)

本项目从 [xiaoleGun 的 Snow 分支](https://github.com/xiaoleGun/kernel_huawei_kirin970/tree/577503531aa9a10660604c58ca2199ce3946c3d4) 继续维护 Linux 4.9.200，属于非官方社区分支。首个目标设备为使用 Android 9 vendor 的华为 P20 Pro（CLT-AL00）。现阶段优先解决构建可靠性与 USB FunctionFS 问题。

**实验阶段，尚未上机启动。** 自动检查覆盖编译和部分代码行为。ADB、相机、充电和实际硬件兼容性仍待验证。此分支没有新增充电策略或 Root 集成。请勿将 CI 产物直接刷入手机。

## 相对 v2.0 的改动

- 合入 [ZYT Studio 的 FunctionFS 修复](https://github.com/zytstudio/kernel_huawei_kirin970/commit/b3be056a44c92bee54ed0f168f6a7382fd40955a)。同步读写使用端点完成状态，解决 USB 枚举后特定路径的 ADB 通信异常。数据线故障和电脑无法枚举设备需要单独排查。
- 移植 Subham Nayak 的 [Python 3 解析器](https://github.com/subhu2008/android_kernel_hw_kirin970/commit/3e0697381e292ba1a21b333cbd1ec39ce7ac4418)、[图生成器](https://github.com/subhu2008/android_kernel_hw_kirin970/commit/46d9c5e16871ceafd3318906134887f0a3702ca5) 与 [DFA 状态比较](https://github.com/subhu2008/android_kernel_hw_kirin970/commit/710a4a8d5d443d2ead05b9f1ceff52efcb85cbb4)修复，去除 CFC 生成器对 Python 2 的依赖。
- Kbuild 在生成成功且文件非空后才替换 CFC 源文件。[回归检查](ci/check-cfc.py)以 Python 2.7.18 干净构建的 v2.0 源码为参照，允许等价重编号，核对 13 个事件、11 个状态和 143 条转换。

## 本地构建

推荐使用 Ubuntu 24.04 和区分大小写的文件系统。Linux 4.9.254 要求 ARM64 使用 GCC 5.1 或更新版本，本实验分支使用 AArch64 GCC 13。既有驱动诊断的处理见[编译检查](ci/stable-process.md)。请使用干净的源码目录。

```bash
sudo apt-get update
sudo apt-get install -y bc binutils-aarch64-linux-gnu bison build-essential gcc-13-aarch64-linux-gnu cpp-aarch64-linux-gnu cpio flex git libelf-dev libssl-dev python3 python-is-python3 zlib1g-dev
git clone --depth 1 --branch feat/snow-stable-4-9 https://github.com/VaporTang/kernel_huawei_kirin970.git
cd kernel_huawei_kirin970
JOBS=4 bash ci/build-snow.sh
(cd out/snow && sha256sum -c SHA256SUMS)
```

根目录 build.sh 调用同一个[构建脚本](ci/build-snow.sh)，使用 merge_kirin970_defconfig，默认采用提交时间。请使用干净的 Git 工作树。切换提交、版本通道或 SOURCE_DATE_EPOCH 时先将 out/ 移到别处，防止旧时间戳混入。运行 `python3 ci/test_snow.py -v` 可以单独测试打包逻辑。

## 社区版本

[ci/VERSION](ci/VERSION) 保存下一目标版本，采用主版本、次版本和修订号三段数字。变更记入 [CHANGELOG.md](CHANGELOG.md)。保留原作者 v1.0 和 v2.0 标签。

| 构建来源 | 目标版本为 2.0.1 时的示例 |
| --- | --- |
| 普通分支或 PR | 2.0.1-dev.g0123456789ab |
| 标签 snow-v2.0.1-rc.1 | 2.0.1-rc.1.g0123456789ab |
| 标签 snow-v2.0.1 | 2.0.1.g0123456789ab |

末尾 12 位十六进制字符标识源码提交。文件名和 kernel.release 中 +community. 后的版本对应。标签必须匹配版本文件。本地复现标签构建时，将 RELEASE_TAG 设为指向当前 HEAD 的已有标签。完成正式标签后，继续开发前先推进目标版本。标签不会自动发布 GitHub Release。

## 打包与校验

[自动构建](.github/workflows/snow.yml)覆盖 snow 推送、PR、snow-v* 标签和手动触发。除 PR 外，成功的构建保留 out/snow/ 产物 14 天。外层 SHA256SUMS 覆盖两个 ZIP 和原始 Image.gz、kernel.config、kernel.release。两个 ZIP 请分目录解压并各自校验内部 SHA256SUMS。ZIP 仅作分发，不包含 Recovery 安装程序。

每包包含一个未签名的独立内核 .img、manifest.json、kernel.config、kernel.release、COPYING 和校验表。两包共用内核载荷。enforcing 请求启用 SELinux 强制执行，permissive 会放宽保护，仅供受控兼容性测试。Android 9 与 2019-11 是沿用的历史头字段，不能据此判断当前补丁水平。校验值用于检测损坏，不能认证发布者。流程不会自动刷写或部署。

## 参与维护

贡献请面向 snow 分支，说明基础提交、配置、机型、vendor 版本、预期行为、实际结果及脱敏日志。请区分编译通过和实机验证。请勿上传设备标识、签名密钥、分区备份或专有固件。保留原作者署名，提交前审查 AI 辅助生成的改动。

感谢 xiaoleGun、华为、Linux 贡献者与麒麟社区。许可见 [COPYING](COPYING) 和各文件声明，附带工具遵循各自许可。另见 [Linux 原始说明](README)。
