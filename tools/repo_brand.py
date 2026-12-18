#!/usr/bin/env python3
# Copyright (c) 2026 Ashutosh Sinha. All rights reserved. Sūci Platform. Proprietary: see LICENSE.
"""Writes a repository's brand files: <slug>-logo.svg (for dark grounds), <slug>-logo-light.svg (for light grounds),
<slug>-mark.svg and <slug>-favicon.svg, from the chosen Sūci mark: proposal F, Books in a DAG (chosen by the owner, December 2026).

Usage:  python3 repo_brand.py <brand-folder> <slug> "<Product word>"     e.g.  brand suci_lake Lake
Then outline the text:  inkscape <file> --export-text-to-path --export-plain-svg --export-filename=<file>
"""
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(next((d for d in (_ROOT / "suci-docs" / "tools", _ROOT / "suchi-docs" / "tools") if d.is_dir()), _ROOT / "suci-docs" / "tools")))
import build_logos as L  # noqa: E402  (the logo proposals: one source for the mark)

MARK = L.mark_dagstack


def lockup(dark, word):
    fg = L.PAPER if dark else L.NAVY
    mac = L.AMBER if dark else L.AMBER_D
    sub = L.MUTED if dark else "#5d6c8c"
    w = 40
    return (f'<g transform="translate(5,4) scale(0.47)">{MARK(dark)}</g>'
            f'<text x="76" y="44" font-family="{L.FONT}" font-weight="800" font-size="{w}" fill="{fg}" letter-spacing="-0.6" aria-label="Sūci">Suci</text>'
            f'<rect x="{76 + w * 0.665}" y="{44 - w * 0.715}" width="{w * 0.47}" height="{w * 0.085}" rx="{w * 0.04}" fill="{mac}"/>'
            f'<text x="176" y="44" font-family="{L.FONT}" font-weight="500" font-size="{w}" fill="{sub}">{word}</text>')


def main():
    folder, slug, word = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    folder.mkdir(parents=True, exist_ok=True)
    head = "<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->"
    width = 176 + int(len(word) * 40 * 0.6) + 10
    for name, dark in (("logo", True), ("logo-light", False)):
        (folder / f"{slug}-{name}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 64" width="{width}" height="64">{head}{L.DEFS}{lockup(dark, word)}</svg>\n')
    (folder / f"{slug}-mark.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120">{head}{L.DEFS}{MARK(False)}</svg>\n')
    (folder / f"{slug}-favicon.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120">{head}{L.DEFS}'
        f'<rect width="120" height="120" rx="26" fill="url(#nv)"/><g transform="translate(12,12) scale(0.8)">{MARK(True)}</g></svg>\n')


if __name__ == "__main__":
    main()
