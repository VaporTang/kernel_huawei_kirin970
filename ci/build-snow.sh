#!/usr/bin/env bash
# Run from a case-sensitive Linux checkout.
set -euo pipefail
cd "$(dirname "$0")/.."
export ARCH=arm64 CROSS_COMPILE=aarch64-linux-android- PATH="$PWD/gcc/bin:$PATH"
export LC_ALL=C TZ=UTC clang=false LOCALVERSION=+community
export KBUILD_BUILD_USER=community KBUILD_BUILD_HOST=snow KBUILD_BUILD_VERSION=1
export KBUILD_BUILD_TIMESTAMP="$(date -u -d "@${SOURCE_DATE_EPOCH:-$(git log -1 --format=%ct)}" '+%a %b %e %T UTC %Y')"
jobs=${JOBS:-$(nproc)}
gen=out/drivers/hisi/tzdriver/cfc_data.c
if [[ -f "$gen" && ! -s "$gen" ]]; then
    echo "Empty CFC output from an earlier build. Start with a clean out directory." >&2
    exit 1
fi
python3 --version
aarch64-linux-android-gcc --version
args=(O=out HOSTCFLAGS="-O2 -fcommon" PYTHON=python3)
make "${args[@]}" merge_kirin970_defconfig
make "${args[@]}" -j"$jobs" Image.gz
test -s "$gen"
python3 ci/check-cfc.py "$gen"
grep -qx 'CONFIG_TEE_CFC=y' out/.config
grep -qx 'CONFIG_USB_F_FS=y' out/.config
grep -q ' cfc_audit_graph$' out/System.map
grep -q ' ffs_epfile_io$' out/System.map
gzip -t out/arch/arm64/boot/Image.gz
mkdir -p out/snow
cp out/arch/arm64/boot/Image.gz out/snow/
cp out/.config out/snow/kernel.config
cp out/include/config/kernel.release out/snow/
(cd out/snow && sha256sum Image.gz kernel.config kernel.release > SHA256SUMS)
