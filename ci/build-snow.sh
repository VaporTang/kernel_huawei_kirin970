#!/usr/bin/env bash
# Run from a clean checkout on a case-sensitive Linux filesystem.
set -euo pipefail
controller=$(cd "$(dirname "$0")" && pwd -P)
cd "$controller/.."
if [[ $# == 2 && "$1" == --compare-parent ]]; then
    port=$(git rev-list -1 HEAD -- Makefile)
    git diff --quiet "$port" HEAD -- . ':!ci/build-snow.sh' ':!.github/workflows/snow.yml' ':!README.md' ':!README.zh-CN.md'
    parent=$(git rev-parse "$port^")
    cd "$2"
    test "$(git rev-parse HEAD)" = "$parent"
    unset GITHUB_OUTPUT GITHUB_STEP_SUMMARY
elif [[ $# != 0 ]]; then
    echo "Usage: $0 [--compare-parent PARENT_WORKTREE]" >&2
    exit 2
fi
export ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- SNOW_KERNEL_ROOT="$PWD"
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
echo "Snow source $(git rev-parse HEAD)"
# The vendor CFC rules invoke the unversioned cross preprocessor directly.
cpp_version=$("${CROSS_COMPILE}cpp" -dumpfullversion)
test "$cpp_version" = "$("${CROSS_COMPILE}gcc-13" -dumpfullversion)"
echo "Cross cpp $cpp_version"
"${CROSS_COMPILE}gcc-13" --version
"${CROSS_COMPILE}ld" --version
# Keep the diagnostics restored after 4.9.224. The wrapper checks only
# the explicitly reviewed GCC 13 failures in this board configuration.
# Frame pointers remain enabled. The distro compiler otherwise allocates
# .eh_frame even with arm64's existing -fno-asynchronous-unwind-tables.
# Select the SysV hash already discarded with .dynsym in vmlinux.lds.S.
args=(O=out HOSTCFLAGS="-O2 -fcommon" PYTHON=python3 CC="$controller/snow_gcc13.py"
      "KCFLAGS=${KCFLAGS:-} -Warray-bounds -Wmaybe-uninitialized -fno-unwind-tables"
      "LD=aarch64-linux-gnu-ld --hash-style=sysv")
make "${args[@]}" merge_kirin970_defconfig
make "${args[@]}" --no-print-directory -Otarget -j"$jobs" Image.gz
# Recheck the actual linked object. DEBUG_SECTION_MISMATCH changes inlining.
# -E fails on a mismatch even when the device config only warns.
(cd out && test -s vmlinux.o && scripts/mod/modpost -E vmlinux.o)
# Check the executable TEE section, relocations and unwanted sections.
"${CROSS_COMPILE}readelf" -SW out/vmlinux >out/snow-sections
grep -E '[[:space:]]\.cfc\.text[[:space:]]+PROGBITS[[:space:]].*[[:space:]]AX[[:space:]]' out/snow-sections
grep -E '[[:space:]]\.rela[[:space:]]+RELA[[:space:]]' out/snow-sections
if grep -E '[[:space:]]\.(gnu\.hash|hash|eh_frame)[[:space:]]' out/snow-sections; then
    echo "Unexpected ARM64 section in final ELF" >&2
    exit 1
fi
grep -qx 'CONFIG_FRAME_POINTER=y' out/.config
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
