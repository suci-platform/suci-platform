#!/usr/bin/env bash
# Copyright (c) 2026 Ashutosh Sinha. All rights reserved. Sūci Platform. Proprietary: see LICENSE.
# Clones every Sūci repository beside this one (skips those already there).
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
parent="$(dirname "$here")"
for name in $(sed -n 's/^  - { name: \([a-z-]*\),.*/\1/p' "$here/platform.yaml"); do
  if [ -d "$parent/$name/.git" ]; then echo "have   $name"; else git clone "https://github.com/suci-platform/$name.git" "$parent/$name"; fi
done
