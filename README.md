# Miku Kernel · Kirin 970 Snow

[简体中文](README.zh-CN.md) · [Build runs](https://github.com/VaporTang/kernel_huawei_kirin970/actions/workflows/snow.yml) · [Original release](https://github.com/xiaoleGun/kernel_huawei_kirin970/releases/tag/v2.0)

Unofficial maintenance fork of [xiaoleGun's Snow branch](https://github.com/xiaoleGun/kernel_huawei_kirin970/tree/577503531aa9a10660604c58ca2199ce3946c3d4), based on Linux 4.9.200. The initial target is a Huawei P20 Pro (CLT-AL00) with an Android 9 vendor partition. Development starts with build reliability and USB FunctionFS.

**Experimental.** The modified kernel has not been boot-tested. CI checks compilation and selected invariants. Hardware compatibility, ADB recovery, camera operation and charging behavior remain unverified. This branch carries no new charging policy or root integration. Do not flash the CI payload directly.

## Changes from v2.0

- [ZYT Studio's FunctionFS fix](https://github.com/zytstudio/kernel_huawei_kirin970/commit/b3be056a44c92bee54ed0f168f6a7382fd40955a) uses the endpoint completion status for synchronous I/O. It addresses a specific ADB failure after USB enumeration. Cable faults and missing host enumeration require separate diagnosis.
- Subham Nayak's Python 3 changes for the [parser](https://github.com/subhu2008/android_kernel_hw_kirin970/commit/3e0697381e292ba1a21b333cbd1ec39ce7ac4418), [graph generator](https://github.com/subhu2008/android_kernel_hw_kirin970/commit/46d9c5e16871ceafd3318906134887f0a3702ca5) and [DFA state comparison](https://github.com/subhu2008/android_kernel_hw_kirin970/commit/710a4a8d5d443d2ead05b9f1ceff52efcb85cbb4) let the CFC generator run without Python 2.
- Kbuild publishes generated CFC source only after successful, nonempty output. The [graph check](ci/check-cfc.py) compares 13 events, 11 states and 143 transitions against a clean Python 2.7.18 v2.0 source build, allowing equivalent renumbering.

## Build

Use Ubuntu 24.04 x86-64 on a case-sensitive filesystem. The tree includes the Android GCC 4.9.x cross-compiler. Its wrapper uses /usr/bin/python, supplied by python-is-python3. Use a fresh checkout for comparisons.

```bash
sudo apt-get update
sudo apt-get install -y bc bison build-essential cpio flex git libelf-dev libssl-dev python3 python-is-python3 zlib1g-dev
git clone --depth 1 --branch snow https://github.com/VaporTang/kernel_huawei_kirin970.git
cd kernel_huawei_kirin970
JOBS=4 bash ci/build-snow.sh
(cd out/snow && sha256sum -c SHA256SUMS)
```

The [build script](ci/build-snow.sh) selects merge_kirin970_defconfig, adds a +community suffix, and checks CFC, FunctionFS and gzip integrity. The timestamp defaults to the commit time. Set SOURCE_DATE_EPOCH to override it. If an old build left an empty cfc_data.c, start with a clean output directory.

[Actions](.github/workflows/snow.yml) runs on pushes and pull requests targeting snow, and on manual dispatch. Successful non-PR builds retain Image.gz, kernel.config, kernel.release and SHA256SUMS for 14 days. Image.gz is a compressed ARM64 kernel without an Android boot header. No release or deployment is automated.

## Contributing

Target snow. Include the base commit, configuration, device model, vendor version, expected and observed behavior, and redacted logs. Distinguish build checks from hardware tests. Never include device identifiers, signing keys, partition dumps or proprietary firmware. Preserve original authorship and review AI-assisted changes.

Thanks to xiaoleGun, Huawei, Linux contributors and the Kirin community. See [COPYING](COPYING), individual file notices and the [original Linux README](README). Bundled tools retain their respective licenses.
