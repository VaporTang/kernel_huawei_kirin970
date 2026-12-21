#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0
"""Snow community version policy, Android kernel packaging and offline checks."""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
import zipfile
import zlib

ROOT = Path(__file__).resolve().parents[1]
MODES = ("enforcing", "permissive")
PAGE = 2048
PREFIX = ("loglevel=4 initcall_debug=n page_tracker=on "
          "unmovable_isolate1=2:192M,3:224M,4:256M "
          "printktimer=0xfff0a000,0x534,0x538 androidboot.selinux=")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def release_prefix():
    source = (ROOT / "Makefile").read_text()
    numbers = []
    for key in ("VERSION", "PATCHLEVEL", "SUBLEVEL"):
        fields = re.findall(rf"^{key}[ \t]*=[ \t]*([0-9]+)[ \t]*$", source, re.M)
        require(len(fields) == 1, "missing or ambiguous " + key)
        numbers.append(fields[0])
    require(numbers[:2] == ["4", "9"], "expected the 4.9 kernel series")
    return ".".join(numbers) + "-Miku-Snow+community."


def version(base, commit, tag=""):
    require(re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}", base, re.ASCII),
            "ci/VERSION must be MAJOR.MINOR.PATCH")
    require(re.fullmatch(r"[0-9a-f]{40}", commit), "expected a full Git commit ID")
    if tag:
        require(re.fullmatch("snow-v" + re.escape(base) + r"(?:-rc\.[1-9][0-9]*)?", tag),
                "tag must match snow-v" + base + " or snow-v" + base + "-rc.N")
        label = tag[6:]
    else:
        label = base + "-dev"
    result = label + ".g" + commit[:12]
    require(len(release_prefix() + result) <= 64, "kernel release too long")
    return result


def cmdline(mode):
    require(mode in MODES, "unknown SELinux profile")
    return PREFIX + mode + " buildvariant=user"


def verify_image(image, payload, mode):
    # Independent little-endian v1 layout matching the original Snow build.sh.
    fields = struct.unpack_from("<8s10I", image)
    require(fields == (b"ANDROID!", len(payload), 0x80000, 0, 0x7C00000, 0,
                       0xF00000, 0x7A00000, PAGE, 1, (9 << 25) | (19 << 4) | 11),
            "unexpected Android header")
    require(image[48:576] == bytes(16) + cmdline(mode).encode().ljust(512, b"\0"),
            "board or command line mismatch")
    legacy_id = hashlib.sha1(payload + struct.pack("<4I", len(payload), 0, 0, 0)).digest()
    require(image[576:1632] == legacy_id + bytes(1036), "legacy boot ID mismatch")
    require(image[1632:PAGE] == struct.pack("<IQI", 0, 0, 1648) + bytes(PAGE - 1648),
            "unexpected v1 header extension")
    require(image[PAGE:] == payload + bytes(-len(payload) % PAGE),
            "kernel or padding mismatch")


def make_image(kernel, target, mode):
    subprocess.run([sys.executable, str(ROOT / "tools/mkbootimg"),
                    "--kernel", str(kernel), "--base", "0", "--cmdline", cmdline(mode),
                    "--tags_offset", "0x07A00000", "--kernel_offset", "0x00080000",
                    "--ramdisk_offset", "0x07C00000", "--header_version", "1",
                    "--pagesize", str(PAGE), "--os_version", "9",
                    "--os_patch_level", "2019-11-01", "--output", str(target)], check=True)
    image = target.read_bytes()
    verify_image(image, kernel.read_bytes(), mode)
    return image


def checksums(files):
    return "".join(hashlib.sha256(data).hexdigest() + "  " + name + "\n"
                   for name, data in sorted(files.items())).encode()


def archive(path, files):
    contents = dict(files, SHA256SUMS=checksums(files))
    with zipfile.ZipFile(path, "w") as z:
        for name, data in sorted(contents.items()):
            info = zipfile.ZipInfo(name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data)
    with zipfile.ZipFile(path) as z:
        require(z.namelist() == sorted(contents), "archive file list mismatch")
        for name, data in contents.items():
            require(z.read(name) == data, "archive round-trip mismatch: " + name)


def package(folder, label, commit, epoch):
    kernel = folder / "Image.gz"
    payload = kernel.read_bytes()
    raw = gzip.decompress(payload)
    release = (folder / "kernel.release").read_text().strip()
    require(release == release_prefix() + label, "wrong release file")
    require(raw[56:60] == b"ARM\x64" and b"Linux version " + release.encode() + b" " in raw,
            "not the expected ARM64 build")
    config = (folder / "kernel.config").read_bytes()
    pos = raw.index(b"IKCFG_ST") + 8
    require(zlib.decompress(raw[pos:], 31) == config, "embedded config mismatch")
    common = {name: (folder / name).read_bytes() for name in ("kernel.config", "kernel.release")}
    common["COPYING"] = (ROOT / "COPYING").read_bytes()
    for mode in MODES:
        stem = "miku-snow-" + label + "-" + mode
        metadata = dict(version=label, commit=commit, kernel_release=release,
                        source_date_epoch=epoch, selinux=mode, header_version=1,
                        board_config="merge_kirin970_defconfig", boot_tested=False,
                        payload_sha256=hashlib.sha256(payload).hexdigest(),
                        source="https://github.com/VaporTang/kernel_huawei_kirin970/tree/" + commit)
        files = dict(common)
        files["manifest.json"] = (json.dumps(metadata, indent=2, sort_keys=True) + "\n").encode()
        with tempfile.TemporaryDirectory() as work:
            files[stem + ".img"] = make_image(kernel, Path(work) / "kernel.img", mode)
        archive(folder / (stem + ".zip"), files)
        print("Verified", stem)
    outputs = {p.name: p.read_bytes() for p in folder.iterdir() if p.name != "SHA256SUMS"}
    (folder / "SHA256SUMS").write_bytes(checksums(outputs))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--package", type=Path)
    args = parser.parse_args()
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    build = version((ROOT / "ci/VERSION").read_text().strip(), sha, os.getenv("SNOW_TAG", ""))
    if args.package:
        package(args.package, build, sha, int(os.environ["SOURCE_DATE_EPOCH"]))
    else:
        print(build)
