#!/usr/bin/env bash
# Run from a clean checkout on a case-sensitive Linux filesystem.
set -euo pipefail
cd "$(dirname "$0")/.."
export ARCH=arm64 CROSS_COMPILE=aarch64-linux-android- PATH="$PWD/gcc/bin:$PATH"
export LC_ALL=C TZ=UTC clang=false
export KBUILD_BUILD_USER=community KBUILD_BUILD_HOST=snow KBUILD_BUILD_VERSION=1
if [[ -n "$(git status --porcelain --untracked-files=normal)" ]]; then
    echo "Commit or move local changes before building a versioned package." >&2
    exit 1
fi
export SNOW_TAG=""
if [[ "${GITHUB_REF_TYPE:-}" == tag ]]; then
    export SNOW_TAG="${GITHUB_REF_NAME:?}"
    test "$(git rev-parse HEAD)" = "${GITHUB_SHA:?}"
elif [[ -n "${RELEASE_TAG:-}" ]]; then
    export SNOW_TAG="$RELEASE_TAG"
    test "$(git rev-parse HEAD)" = "$(git rev-parse --verify "refs/tags/$SNOW_TAG^{commit}")"
fi
version=$(python3 ci/snow.py)
export LOCALVERSION="+community.$version"
epoch=${SOURCE_DATE_EPOCH:-$(git log -1 --format=%ct)}
export SOURCE_DATE_EPOCH="$epoch"
stamp=$(date -u -d "@$epoch" '+%a %b %e %T UTC %Y')
export KBUILD_BUILD_TIMESTAMP="$stamp"
jobs=${JOBS:-$(nproc)}
gen=out/drivers/hisi/tzdriver/cfc_data.c
if [[ -f "$gen" && ! -s "$gen" ]]; then
    echo "Empty CFC output from an earlier build. Start with a clean out directory." >&2
    exit 1
fi
# Old Kbuild may retain compile.h and the initramfs across timestamp changes.
if [[ -e out/Makefile || -e out/.config || -e out/.snow-build ]]; then
    if [[ ! -f out/.snow-build || $(cat out/.snow-build) != "$version $epoch" ]]; then
        echo "Different build inputs. Move out/ aside before rebuilding." >&2
        exit 1
    fi
fi
mkdir -p out
printf '%s %s\n' "$version" "$epoch" >out/.snow-build
python3 --version
aarch64-linux-android-gcc --version
# Linux 4.9.224 disables diagnostics that Snow's bundled GCC 4.9
# previously reported. Keep the baseline visible in maintenance builds.
args=(O=out HOSTCFLAGS="-O2 -fcommon" PYTHON=python3
      "KCFLAGS=${KCFLAGS:-} -Warray-bounds -Wmaybe-uninitialized")
make "${args[@]}" merge_kirin970_defconfig
make "${args[@]}" -j"$jobs" Image.gz
# Recheck the actual linked object. DEBUG_SECTION_MISMATCH changes inlining.
# -E fails on a mismatch even when the device config only warns.
(cd out && test -s vmlinux.o && scripts/mod/modpost -E vmlinux.o)
# Check the final ELF too: the TEE code must be allocated and executable.
"${CROSS_COMPILE}readelf" -SW out/vmlinux |
    grep -E '[[:space:]]\.cfc\.text[[:space:]]+PROGBITS[[:space:]].*[[:space:]]AX[[:space:]]'
test -s "$gen"
python3 ci/check-cfc.py "$gen"
grep -qx 'CONFIG_TEE_CFC=y' out/.config
grep -qx 'CONFIG_USB_F_FS=y' out/.config
grep -q ' cfc_audit_graph$' out/System.map
grep -q ' ffs_epfile_io$' out/System.map
gzip -t out/arch/arm64/boot/Image.gz
stage=$(mktemp -d out/.snow-package.XXXXXXXX)
cp out/arch/arm64/boot/Image.gz "$stage/"
cp out/.config "$stage/kernel.config"
cp out/include/config/kernel.release "$stage/"
python3 ci/snow.py --package "$stage"
(cd "$stage" && sha256sum -c SHA256SUMS)
if [[ -e out/snow ]]; then
    previous=$(mktemp -d out/.snow-previous.XXXXXXXX)
    mv out/snow "$previous/"
    echo "Previous package retained under $previous/"
fi
mv "$stage" out/snow
if [[ -n "${GITHUB_OUTPUT:-}" ]]; then
    echo "version=$version" >>"$GITHUB_OUTPUT"
fi
if [[ -n "${GITHUB_STEP_SUMMARY:-}" ]]; then
    {
        echo "## Snow $version"
        echo 'Experimental kernel-only packages. No device boot test.'
        echo 'The permissive profile relaxes SELinux enforcement.'
        echo '~~~'
        cat out/snow/kernel.release out/snow/SHA256SUMS
        echo '~~~'
    } >>"$GITHUB_STEP_SUMMARY"
fi
