# Miku Kernel · Kirin 970 Snow

**Feature freeze · Linux 4.9.337.** Experimental port from Snow 4.9.200. Hardware testing is pending. Keep the running kernel and recovery image until an authorized regression run. See the [freeze and port notes](ci/stable.md).

[简体中文](README.zh-CN.md) · [Build runs](https://github.com/VaporTang/kernel_huawei_kirin970/actions/workflows/snow.yml) · [Original release](https://github.com/xiaoleGun/kernel_huawei_kirin970/releases/tag/v2.0)

Unofficial maintenance fork of [xiaoleGun's Snow branch](https://github.com/xiaoleGun/kernel_huawei_kirin970/tree/577503531aa9a10660604c58ca2199ce3946c3d4), based on Linux 4.9.200. The initial target is a Huawei P20 Pro (CLT-AL00) with an Android 9 vendor partition. Development starts with build reliability and USB FunctionFS.

**Experimental.** The modified kernel has not been boot-tested. CI checks compilation and selected invariants. Hardware compatibility, ADB recovery, camera operation and charging behavior remain unverified. This branch carries no new charging policy or root integration. Do not flash the CI payload directly.

## Changes from v2.0

- [ZYT Studio's FunctionFS fix](https://github.com/zytstudio/kernel_huawei_kirin970/commit/b3be056a44c92bee54ed0f168f6a7382fd40955a) uses the endpoint completion status for synchronous I/O. It addresses a specific ADB failure after USB enumeration. Cable faults and missing host enumeration require separate diagnosis.
- Subham Nayak's Python 3 changes for the [parser](https://github.com/subhu2008/android_kernel_hw_kirin970/commit/3e0697381e292ba1a21b333cbd1ec39ce7ac4418), [graph generator](https://github.com/subhu2008/android_kernel_hw_kirin970/commit/46d9c5e16871ceafd3318906134887f0a3702ca5) and [DFA state comparison](https://github.com/subhu2008/android_kernel_hw_kirin970/commit/710a4a8d5d443d2ead05b9f1ceff52efcb85cbb4) let the CFC generator run without Python 2.
- Kbuild publishes generated CFC source only after successful, nonempty output. The [graph check](ci/check-cfc.py) compares 13 events, 11 states and 143 transitions against a clean Python 2.7.18 v2.0 source build, allowing equivalent renumbering.

## Build

Use Ubuntu 24.04 on a case-sensitive filesystem. Linux 4.9.254 requires GCC 5.1 or newer on ARM64. This experimental branch uses AArch64 GCC 13. See the [compiler checks](ci/stable-process.md) for the inherited driver diagnostics. Start with a clean checkout.

```bash
sudo apt-get update
sudo apt-get install -y bc binutils-aarch64-linux-gnu bison build-essential gcc-13-aarch64-linux-gnu cpp-aarch64-linux-gnu cpio flex git libelf-dev libssl-dev python3 python-is-python3 zlib1g-dev
git clone --depth 1 --branch feat/snow-stable-4-9 https://github.com/VaporTang/kernel_huawei_kirin970.git
cd kernel_huawei_kirin970
JOBS=4 bash ci/build-snow.sh
(cd out/snow && sha256sum -c SHA256SUMS)
```

The root build.sh calls the same [build script](ci/build-snow.sh). It uses merge_kirin970_defconfig and defaults to the commit time. A clean Git checkout is required. Move out/ aside if you change commits, version channels or SOURCE_DATE_EPOCH. This avoids stale generated timestamps. Run `python3 ci/test_snow.py -v` to test packaging without a kernel build.

## Community versions

[ci/VERSION](ci/VERSION) contains the next MAJOR.MINOR.PATCH target. Keep [CHANGELOG.md](CHANGELOG.md) up to date. The upstream v1.0 and v2.0 tags remain untouched.

| Build input | Example when the target is 2.0.1 |
| --- | --- |
| Branch or PR | 2.0.1-dev.g0123456789ab |
| Tag snow-v2.0.1-rc.1 | 2.0.1-rc.1.g0123456789ab |
| Tag snow-v2.0.1 | 2.0.1.g0123456789ab |

The 12 hex digits identify the source commit. The same version appears in filenames and kernel.release after +community. Tags must match the version file. To reproduce a tag locally set RELEASE_TAG to an existing tag pointing at HEAD. After a final tag, advance the target before further development. Tags do not publish GitHub Releases.

## Packages

[Actions](.github/workflows/snow.yml) runs for snow pushes and PRs, snow-v* tags and manual requests. Successful non-PR runs retain out/snow/ for 14 days. The outer SHA256SUMS covers both ZIPs and the raw Image.gz, kernel.config and kernel.release. Check the inner SHA256SUMS in each separately extracted ZIP. ZIPs are transport archives without recovery installers.

Each archive includes one unsigned, kernel-only .img, manifest.json, kernel.config, kernel.release, COPYING and checksums. Both profiles use the same payload. The enforcing profile requests SELinux enforcement. The permissive profile relaxes enforcement and is for controlled compatibility tests only. The Android 9 and 2019-11 values are inherited header fields and convey no current patch guarantee. Checksums detect corruption and provide no publisher authentication. No flashing or deployment is automated.

## Contributing

Target snow. Include the base commit, configuration, device model, vendor version, expected and observed behavior, and redacted logs. Distinguish build checks from hardware tests. Never include device identifiers, signing keys, partition dumps or proprietary firmware. Preserve original authorship and review AI-assisted changes.

Thanks to xiaoleGun, Huawei, Linux contributors and the Kirin community. See [COPYING](COPYING), individual file notices and the [original Linux README](README). Bundled tools retain their respective licenses.
