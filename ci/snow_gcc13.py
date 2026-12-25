#!/usr/bin/python3 -S
"""Preserve strict Kbuild diagnostics, including vendor -Werror, with GCC 13.

Only retry a failed Snow object when *all* its promoted diagnostics match the
reviewed 4.9.253 baseline. The retry must emit exactly those as warnings.
No flags change for any other target. See ci/stable-process.md.
"""
import os
import sys

GCC = "aarch64-linux-gnu-gcc-13"
BASELINE = os.path.join(os.path.dirname(os.path.realpath(__file__)), "gcc13-legacy.tsv")


def object_name(args):
    # Kbuild may pass a .tmp_ file before its final rename.
    if args[-4:-2] != ["-c", "-o"] or not args[-2].endswith(".o"):
        return ""
    folder, name = os.path.split(args[-2])
    return os.path.normpath(os.path.join(folder, name.removeprefix(".tmp_")))


def legacy(obj, path=BASELINE):
    entries = {}
    with open(path, encoding="ascii") as data:
        for row in data:
            if row.startswith(obj + "\t"):
                _, location, group, digest, count = row.split()
                entries[location, group, digest] = int(count)
    return entries


def diagnostics(data, root, promoted):
    import hashlib
    import re
    from collections import Counter

    pattern = re.compile(rb"([^:\n]+):(\d+):(\d+): " +
                         (rb"error: (.+) \[-Werror=" if promoted else rb"warning: (.+) \[-W") +
                         rb"([a-z0-9-]+)=?\]")
    result = Counter()
    for line in data.splitlines():
        match = pattern.fullmatch(line)
        if match is None:
            continue
        path, row, col, text, group = match.groups()
        filename = os.path.realpath(os.fsdecode(path))
        relative = os.path.relpath(filename, root)
        if relative.startswith("../"):
            continue
        with open(filename, "rb") as source:
            content = source.read().split(b"\n")[int(row) - 1]
        digest = hashlib.sha256(content + b"\0" + text).hexdigest()
        loc = f"{relative}:{int(row)}:{int(col)}"
        result[loc, group.decode("ascii"), digest] += 1
    return result


def compile_legacy(args, approved, root, run):
    import re
    from collections import Counter

    first = run([GCC, *args])
    if first.returncode != 1:
        return first.returncode, first.stderr
    errors = diagnostics(first.stderr, root, True)
    # Also reject an unparsed error in a file that has known diagnostics.
    count = len(re.findall(rb"(?m)(?:^|: )(?:fatal )?error: ", first.stderr))
    if not errors or sum(errors.values()) != count or errors - Counter(approved):
        return 1, first.stderr
    flags = sorted({f"-Wno-error={key[1]}" for key in errors})
    second = run([GCC, *args, *flags])
    if second.returncode:
        return second.returncode, second.stderr
    previous = diagnostics(first.stderr, root, False)
    current = diagnostics(second.stderr, root, False)
    if current != previous + errors:
        return 1, first.stderr + b"Snow GCC 13 retry changed diagnostics\n"
    return 0, second.stderr


def main(args):
    # Kbuild unexports LC_ALL. Undo Python locale coercion for GCC's quotes.
    os.environ["LC_ALL"] = "C"
    obj = object_name(args)
    approved = legacy(obj) if obj else {}
    if not approved:
        os.execvp(GCC, [GCC, *args])
    import subprocess

    def run(command):
        return subprocess.run(command, stderr=subprocess.PIPE, check=False)

    code, data = compile_legacy(args, approved, os.path.realpath(os.environ["SNOW_KERNEL_ROOT"]), run)
    sys.stderr.buffer.write(data)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
