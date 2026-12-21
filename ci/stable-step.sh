#!/usr/bin/env bash
# Run from the kernel repository root. The staged tree is checked before commit.
set -euo pipefail
case "$1" in
  staged)
    increment=$2
    sums=$3
    shift 3
    digest=$(awk -v key="$(basename "$increment")" '$2 == key {print $1}' "$sums")
    git diff --cached --check
    python3 ci/test_stable_gate.py
    python3 ci/stable_gate.py patch HEAD "$(git write-tree)" "$increment" "$digest" "$@"
    ;;
  logs)
    python3 ci/stable_gate.py warnings "$2" "$3"
    ;;
  *) exit 2 ;;
esac
