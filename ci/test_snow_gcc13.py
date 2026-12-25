#!/usr/bin/env python3
"""No compiler invocation. Verify the fail-closed diagnostic retry policy."""
import collections
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

import snow_gcc13 as gcc


class Guard(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = os.path.realpath(tmp.name)
        self.src = Path(self.root) / "source.c"
        self.src.write_bytes(b"int *p;\n")
        self.error = os.fsencode(self.src) + b":1:3: error: old issue [-Werror=array-bounds=]\n"
        self.warning = self.error.replace(b"error:", b"warning:").replace(b"-Werror=", b"-W")
        self.approved = gcc.diagnostics(self.error, self.root, True)
        self.assertEqual(sum(self.approved.values()), 1)
        self.calls = []

    def check(self, first, second=b"", code=1, retry=0):
        def run(argv):
            self.calls.append(argv)
            if len(self.calls) == 1:
                return subprocess.CompletedProcess(argv, code, stderr=first)
            return subprocess.CompletedProcess(argv, retry, stderr=second)
        return gcc.compile_legacy(["-O2", "source.c"], self.approved, self.root, run)

    def test_names(self):
        self.assertEqual(gcc.object_name(["-c", "-o", "a/../b/.tmp_file.o", "file.c"]), "b/file.o")
        self.assertEqual(gcc.object_name(["-c", "-o", "sub/file.o", "file.c"]), "sub/file.o")
        self.assertEqual(gcc.object_name(["-o", "file.o"]), "")
        self.assertFalse(gcc.legacy("not-listed.o"))

    def test_manifest(self):
        with open(gcc.BASELINE, encoding="ascii") as f:
            rows = [line.split() for line in f if not line.startswith("#")]
        groups = collections.Counter()
        for obj, loc, flag, fingerprint, count in rows:
            self.assertEqual(gcc.legacy(obj)[loc, flag, fingerprint], int(count))
            self.assertRegex(fingerprint, r"^[0-9a-f]{64}$")
            groups[obj] += int(count)
        self.assertEqual((len(groups), len(rows), sum(groups.values())), (53, 146, 163))

    def test_success(self):
        self.assertEqual(self.check(self.warning, code=0), (0, self.warning))
        self.assertEqual(len(self.calls), 1)

    def test_exact_retry(self):
        first = self.error + b"  44 | print(\"return error: %d\");\n"
        self.assertEqual(self.check(first, self.warning), (0, self.warning))
        self.assertEqual(self.calls[1], self.calls[0] + ["-Wno-error=array-bounds"])

    def test_source_drift(self):
        self.src.write_bytes(b"int *q;\n")
        self.assertEqual(self.check(self.error), (1, self.error))
        self.assertEqual(len(self.calls), 1)

    def test_changed_and_extra_errors(self):
        for err in (self.error * 2, self.error.replace(b"old", b"new"),
                    self.error.replace(b":3:", b":4:"),
                    self.error + b"cc1: fatal error: compiler problem\n",
                    self.error + b"source.c:2:1: error: unclassified\n"):
            self.calls.clear()
            self.assertEqual(self.check(err), (1, err))
            self.assertEqual(len(self.calls), 1)

    def test_lost_or_added_warning(self):
        for output in (b"", self.warning * 2, self.warning.replace(b"old", b"new")):
            self.calls.clear()
            self.assertEqual(self.check(self.error, output)[0], 1)

    def test_failed_retry(self):
        self.assertEqual(self.check(self.error, b"failure", retry=2), (2, b"failure"))

    def test_prior_warning(self):
        other = self.warning.replace(b"old", b"other")
        self.assertEqual(self.check(other + self.error, other + self.warning), (0, other + self.warning))


if __name__ == "__main__":
    unittest.main()
