#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0
import gzip
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

import snow

SHA = "0123456789abcdef" * 2 + "01234567"


class SnowTests(unittest.TestCase):
    def test_version_channels(self):
        for tag, expected in [("", "2.0.1-dev"), ("snow-v2.0.1-rc.2", "2.0.1-rc.2"),
                              ("snow-v2.0.1", "2.0.1")]:
            self.assertEqual(snow.version("2.0.1", SHA, tag), expected + ".g" + SHA[:12])

    def test_bad_tags(self):
        for tag in ("v2.0", "snow-v2.0.2", "snow-v2.0.1-rc.0", "snow-v2.0.1-rc.01",
                    "snow-v2.0.1-beta", "snow-v2.0.1/other"):
            with self.assertRaises(ValueError):
                snow.version("2.0.1", SHA, tag)
        for base in ("02.0.1", "2.0", "2.0.1-dev", "../2.0.1"):
            with self.assertRaises(ValueError):
                snow.version(base, SHA)

    def test_header_corruption_and_profile_mixup(self):
        with tempfile.TemporaryDirectory() as tmp:
            k = Path(tmp) / "Image.gz"
            k.write_bytes(gzip.compress(b"test", mtime=0))
            image = snow.make_image(k, Path(tmp) / "kernel.img", "enforcing")
            with self.assertRaises(ValueError):
                snow.verify_image(image, k.read_bytes(), "permissive")
            for i in (0, 8, 36, 64, 576, 1644, 2048, -1):
                broken = bytearray(image)
                broken[i] ^= 1
                with self.assertRaises(ValueError):
                    snow.verify_image(broken, k.read_bytes(), "enforcing")

    def test_packages(self):
        label = snow.version("2.0.1", SHA)
        release = snow.release_prefix() + label
        config = b"CONFIG_TEST=y\n"
        data = (bytes(56) + b"ARM\x64Linux version " + release.encode() +
                b" (test)\nIKCFG_ST" + gzip.compress(config, mtime=0) + b"IKCFG_ED")
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            (p / "Image.gz").write_bytes(gzip.compress(data, mtime=0))
            (p / "kernel.config").write_bytes(config)
            (p / "kernel.release").write_text(release + "\n")
            snow.package(p, label, SHA, 1700000000)
            (p / "kernel.release").write_text("4.9.0-Miku-Snow+community." + label)
            with self.assertRaisesRegex(ValueError, "wrong release file"):
                snow.package(p, label, SHA, 1700000000)
            (p / "kernel.release").write_text(release + "\n")
            sums = (p / "SHA256SUMS").read_bytes()
            self.assertEqual(len(list(p.glob("*.zip"))), 2)
            for path in p.glob("*.zip"):
                with zipfile.ZipFile(path) as z:
                    manifest = json.loads(z.read("manifest.json"))
                    self.assertEqual(manifest["commit"], SHA)
                    self.assertEqual(manifest["selinux"], path.stem.split("-")[-1])
                    self.assertFalse(manifest["boot_tested"])
                    snow.verify_image(z.read(path.stem + ".img"),
                                      (p / "Image.gz").read_bytes(), manifest["selinux"])
            snow.package(p, label, SHA, 1700000000)
            self.assertEqual(sums, (p / "SHA256SUMS").read_bytes())
            (p / "kernel.config").write_bytes(b"wrong")
            with self.assertRaisesRegex(ValueError, "config mismatch"):
                snow.package(p, label, SHA, 1700000000)


if __name__ == "__main__":
    unittest.main()
