#!/usr/bin/env python3
# Copyright (c) 2026 Ashutosh Sinha. All rights reserved. Sūci Platform. Proprietary: see LICENSE.
"""Seeds a Sūci repository from a Drishti release snapshot (Sprint 0).

Usage:  python3 seed_from_drishti.py <profile> <folder>
        profile: tools | lake

The folder holds an extracted release (git archive of the Drishti repository's main).
The script renames Java package folders, file names, then text in every UTF-8 file:
packages, Maven coordinates, product names, the Python package and the Java release (21 -> 25).
Binary files and test fixtures' data are never touched. It prints what it changed.

Since Drishti i10 (Tools 1.2.0, Lake 0.9.5) upstream packages and groupIds are com.ash.drishtiplatform.<product>. The script first maps
the Tools and Lake forms of that prefix back to com.ash.<product> (dotted, slash, regex-escaped and Windows path forms, and the package
folders), then applies the Sūci rules. Other Drishti products (com.ash.drishtiplatform.framework, .rachana, .api ...) are left alone.
Folders skipped (SKIP_DIRS) are matched below the given folder only, so the snapshot may be extracted anywhere.
"""
import os
import sys
from pathlib import Path

def _i10(product):
    """com.ash.drishtiplatform.<product> -> com.ash.<product>, in every spelling."""
    return [
        (f"com/ash/drishtiplatform/{product}", f"com/ash/{product}"),
        (f"com\\\\.ash\\\\.drishtiplatform\\\\.{product}", f"com\\\\.ash\\\\.{product}"),   # regex in Java strings
        (f"com\\.ash\\.drishtiplatform\\.{product}", f"com\\.ash\\.{product}"),           # raw regex
        (f"com\\ash\\drishtiplatform\\{product}", f"com\\ash\\{product}"),              # Windows path
        (f"com.ash.drishtiplatform.{product}", f"com.ash.{product}"),
    ]


TOOLS = _i10("tools") + [
    ("com/ash/tools", "com/ash/suci/tools"),
    ("com\\\\.ash\\\\.tools", "com\\\\.ash\\\\.suci\\\\.tools"),
    ("com\\.ash\\.tools", "com\\.ash\\.suci\\.tools"),                  # raw regex
    ("com\\ash\\tools\\", "com\\ash\\suci\\tools\\"),                  # Windows path      # regex in Java strings
    ("com.ash.tools", "com.ash.suci.tools"),
    ("Drishti Tools", "Sūci Tools"),
    ("drishti-tools", "suci-tools"),
    ("drishti_tools", "suci_tools"),
    ("drishti.tools.version", "suci.tools.version"),
    ("<maven.compiler.release>21</maven.compiler.release>", "<maven.compiler.release>25</maven.compiler.release>"),
]
LAKE = _i10("lake") + TOOLS + [
    ("com/ash/lake", "com/ash/suci/lake"),
    ("com\\\\.ash\\\\.lake", "com\\\\.ash\\\\.suci\\\\.lake"),
    ("com\\.ash\\.lake", "com\\.ash\\.suci\\.lake"),                  # raw regex
    ("com\\ash\\lake\\", "com\\ash\\suci\\lake\\"),                  # Windows path
    ("com.ash.lake", "com.ash.suci.lake"),
    ("Drishti Lake", "Sūci Lake"),
    ("drishti-lake", "suci-lake"),
    ("drishti_lake", "suci_lake"),
    ("DrishtiFileIO", "SuciFileIO"),
]
PROFILES = {"tools": (TOOLS, [("tools", "suci/tools")]), "lake": (LAKE, [("lake", "suci/lake")])}
FILE_NAMES = [("drishti-tools", "suci-tools"), ("drishti_tools", "suci_tools"), ("drishti-lake", "suci-lake"),
              ("drishti_lake", "suci_lake"), ("DrishtiFileIO", "SuciFileIO")]
SKIP_DIRS = {".git", "target", "node_modules", "__pycache__"}


def skipped(root: Path, p: Path) -> bool:
    return any(s in SKIP_DIRS for s in p.relative_to(root).parts)


def unwrap_i10(root: Path, products):
    """com/ash/drishtiplatform/<x>  ->  com/ash/<x> (before move_packages), in every source set."""
    for x in products:
        for d in sorted(root.rglob(f"com/ash/drishtiplatform/{x}")):
            if not d.is_dir() or skipped(root, d):
                continue
            target = d.parent.parent / x
            d.rename(target)
            print("moved", d.relative_to(root), "->", target.relative_to(root))
            try:
                d.parent.rmdir()                  # only when empty
            except OSError:
                pass


def move_packages(root: Path, moves):
    """com/ash/<x>  ->  com/ash/suci/<x>, in every source set."""
    for old, new in moves:
        for d in sorted(root.rglob(f"com/ash/{old}")):
            if not d.is_dir() or skipped(root, d):
                continue
            target = d.parent / new
            target.parent.mkdir(parents=True, exist_ok=True)
            d.rename(target)
            print("moved", d.relative_to(root), "->", target.relative_to(root))


def rename_files(root: Path):
    for p in sorted(root.rglob("*"), key=lambda x: -len(x.parts)):
        if skipped(root, p):
            continue
        name = p.name
        for a, b in FILE_NAMES:
            name = name.replace(a, b)
        if name != p.name:
            p.rename(p.with_name(name))
            print("renamed", p.relative_to(root), "->", name)


def replace_text(root: Path, rules):
    changed = 0
    for dirpath, dirnames, files in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in files:
            p = Path(dirpath) / f
            try:
                text = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue                      # binary: never touched
            new = text
            for a, b in rules:
                new = new.replace(a, b)
            if new != text:
                p.write_text(new, encoding="utf-8")
                changed += 1
    print("text changed in", changed, "files")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in PROFILES:
        sys.exit(__doc__)
    rules, moves = PROFILES[sys.argv[1]]
    root = Path(sys.argv[2]).resolve()
    unwrap_i10(root, ["tools", "lake"] if sys.argv[1] == "lake" else ["tools"])
    move_packages(root, moves)
    if sys.argv[1] == "lake":                  # Lake also imports Tools' packages
        move_packages(root, [])
    rename_files(root)
    replace_text(root, rules)


if __name__ == "__main__":
    main()
