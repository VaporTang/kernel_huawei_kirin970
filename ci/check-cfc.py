#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0
"""Regression check for the Snow v2.0 CFC rules, independent of graph numbering."""
import hashlib
import json
import re
import sys
from pathlib import Path


def canonical_graph(source):
    events = re.findall(r"\{(\d+), \(u64\)(\w+)\}", source)
    rows = [
        list(map(int, re.findall(r"\d+", line)))
        for line in source.split(".states = {", 1)[1].splitlines()
        if "{" in line
    ]
    if (len(events) != 13 or len(set(name for _, name in events)) != 13
            or len(rows) != 11 or any(len(row) != 14 for row in rows)):
        raise ValueError("unexpected CFC graph shape")
    # Preserve the stop and entry states. Traverse other states by event name.
    order = sorted(range(len(events)), key=lambda i: events[i][1])
    ids = {0: 0, 1: 1}
    queue = [0, 1]
    result = []
    for state in queue:
        row = rows[state]
        edges = []
        for i in order:
            target = row[i + 1]
            if target not in ids:
                ids[target] = len(ids)
                queue.append(target)
            flags, name = events[i]
            edges.append((name, int(flags), ids[target]))
        result.append((row[0], edges))
    if len(ids) != len(rows):
        raise ValueError("unreachable CFC state")
    return json.dumps(result, separators=(",", ":")).encode("ascii")


if __name__ == "__main__":
    # Reference verified against the clean Python 2.7.18 Snow v2.0 build.
    expected = "bf3aa312804ccc57b3a88afe6e14fcbd5520690919fcd2c24af98c2dc9260389"
    digest = hashlib.sha256(canonical_graph(Path(sys.argv[1]).read_text())).hexdigest()
    if digest != expected:
        sys.exit("Unexpected CFC graph: " + digest)
    print("CFC graph OK: 13 events, 11 states, 143 transitions")
