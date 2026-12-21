"""Check a proposed Snow port and compare two complete Snow build logs."""
import argparse
from collections import Counter
import hashlib
import lzma
from pathlib import Path
import re
import subprocess


def git(*args):
    return subprocess.check_output(['git', *args])


def warnings(text):
    result = Counter()
    for line in text.splitlines():
        line = re.sub(r'^.*?\d{4}-\d\d-\d\dT[\d:.]+Z ', '', line)
        if re.search(r'\bwarning:', line, re.I):
            result[re.sub(r':\d+(?::\d+)?:', ':', line.strip())] += 1
    return result


def compare(old, new):
    for text in (old, new):
        if not all(x in text for x in ('CFC graph OK', 'Image.gz: OK',
                                       '-enforcing.zip: OK', '-permissive.zip: OK')):
            raise ValueError('incomplete Snow log')
    a, b = warnings(old), warnings(new)
    print('warnings', sum(a.values()), '->', sum(b.values()))
    for label, changes in [('added', b-a), ('removed', a-b)]:
        for line, count in sorted(changes.items()):
            print(label, count, line)
    return bool(b-a)


def tree(ref):
    return {path: meta.split()[2] for meta, path in
            (row.split('\t', 1) for row in git('ls-tree', '-r', ref).decode().splitlines())}


def classify(part, before, after, read):
    index = re.search(rb'(?m)^index ([0-9a-f]+)\.\.([0-9a-f]+)', part)
    if index and (after or '0'*40).startswith(index[2].decode()):
        return 'present' if before == after else 'exact'
    if not before or not after:
        return 'missing'
    old, new = read(before), read(after)
    blocks = re.split(rb'(?m)^@@ .*?@@[^\n]*\n', part)[1:]
    if not blocks:
        return 'review'
    seen = set()
    for chunk in blocks:
        pre, post = [b''.join(line[1:] for line in chunk.splitlines(True)
                             if line[:1] in (b' ', sign)) for sign in (b'-', b'+')]
        if not pre or not post or new.count(post) != 1:
            return 'review'
        if old.count(pre) == 1 and not old.count(post):
            seen.add('context')
        elif old.count(post) == 1 and not old.count(pre):
            seen.add('present')
        else:
            return 'review'
    return seen.pop() if len(seen) == 1 else 'review'


def check_patch(base, target, patch, digest, reviewed):
    raw = patch.read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError('increment digest mismatch')
    a, b = tree(base), tree(target)
    def read(blob):
        return git('cat-file', 'blob', blob)

    def version(t):
        values = [int(re.search(rb'(?m)^'+k+rb' = (\d+)$', read(t['Makefile']))[1])
                  for k in (b'VERSION', b'PATCHLEVEL', b'SUBLEVEL')]
        if values[:2] != [4, 9]:
            raise ValueError('expected Linux 4.9')
        return values[2]

    n = version(b)
    if version(a) != n-1 or patch.name != f'patch-4.9.{n-1}-{n}.xz':
        raise ValueError('non-adjacent kernel or wrong increment')
    parts = re.split(rb'(?m)(?=^diff --git )', lzma.decompress(raw))
    counts = Counter()
    exceptions = set()
    paths = set()
    for part in parts:
        if not part.startswith(b'diff --git '):
            continue
        _, _, src, dst = part.splitlines()[0].decode().split()
        path = src[2:]
        if path != dst[2:] or path in paths:
            raise ValueError('inspect rename or repeated path: '+path)
        paths.add(path)
        kind = classify(part, a.get(path), b.get(path), read)
        counts[kind] += 1
        if kind in ('review', 'missing'):
            exceptions.add(path)
        if kind not in ('exact', 'context'):
            print(kind, path)
    for path in sorted(a.keys() | b.keys()):
        if (path not in paths and a.get(path) != b.get(path) and
                path not in ('ci/stable.md', 'README.md', 'README.zh-CN.md')):
            print('additional', path)
            exceptions.add(path)
    if 'Makefile' not in paths:
        raise ValueError('no upstream Makefile')
    print(dict(counts))
    if exceptions != set(reviewed):
        print('unreviewed or stale exceptions:', sorted(exceptions ^ set(reviewed)))
        return True
    return False


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest='mode', required=True)
    p = modes.add_parser('patch')
    p.add_argument('base')
    p.add_argument('target')
    p.add_argument('increment', type=Path)
    p.add_argument('sha256')
    p.add_argument('--reviewed', action='append', default=[])
    w = modes.add_parser('warnings')
    w.add_argument('logs', nargs=2, type=Path)
    args = parser.parse_args()
    if args.mode == 'warnings':
        failed = compare(*(p.read_text(errors='replace') for p in args.logs))
    else:
        failed = check_patch(args.base, args.target, args.increment,
                             args.sha256, args.reviewed)
    raise SystemExit(int(failed))
