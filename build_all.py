#!/usr/bin/env python3
# Copyright (c) 2026 Ashutosh Sinha. All rights reserved. Sūci Platform. Proprietary: see LICENSE.
"""Builds the Sūci platform in order: Sūci Tools -> Sūci Lake -> Sūci Server (each installs its jars before the next builds), then tests
the Python repositories. Run from anywhere; the repositories sit beside this one (clone_all.sh).

    python3 build_all.py                 # everything
    python3 build_all.py --only suci-lake
    MAVEN_ARGS="-Dmaven.repo.local=/path/m2" python3 build_all.py      # a private Maven repository

Needs JDK 25 (JAVA_HOME) and uv. Exit 0 when every build and test passes.
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent
JAVA = ["suci-tools", "suci-lake", "suci-server"]          # install order
PYTHON = ["suci-ui", "suci-ml", "suci-packs", "suci-testdata"]


def run(cmd, cwd):
    print(f"\n== {cwd.name if cwd.name != 'java' else cwd.parent.name}: {' '.join(cmd)}", flush=True)
    return subprocess.call(cmd, cwd=cwd)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="one repository")
    a = ap.parse_args()
    extra = os.environ.get("MAVEN_ARGS", "").split()
    failed = []
    for name in JAVA + PYTHON:
        if a.only and name != a.only:
            continue
        root = PARENT / name
        if not root.is_dir():
            print(f"missing {name}: run clone_all.sh"); failed.append(name); continue
        if name in JAVA:
            mvnw = "mvnw.cmd" if os.name == "nt" else "./mvnw"
            rc = run([mvnw, "-B", *extra, "clean", "install"], root / "java")
        else:
            if not shutil.which("uv"):
                print("uv is needed for the Python repositories"); failed.append(name); continue
            rc = run(["uv", "run", "--extra", "test", "pytest", "-q"], root)
        if rc:
            failed.append(name)
            if name in JAVA:
                break                     # the next Java product builds against this one
    print("\nfailed: " + ", ".join(failed) if failed else "\nall green")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
