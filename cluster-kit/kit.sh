#!/usr/bin/env bash
# Copyright (c) 2026 Ashutosh Sinha. All rights reserved. Sūci Platform. Proprietary: see LICENSE.
# The 3-node cluster kit. Needs Docker with Compose, JDK 25 (for the jar) and the repositories cloned beside suci-platform.
#   ./kit.sh up        build the server jar and the images, start PostgreSQL, suci-1..3 and the console (http://localhost:19480)
#   ./kit.sh status    the cluster as each node sees it
#   ./kit.sh stop N    stop node suci-N (watch the others take over);  ./kit.sh start N  bring it back
#   ./kit.sh logs [service]    ./kit.sh down (keeps the data)    ./kit.sh reset (removes the data too)
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
dc() { docker compose -f "$here/compose.yaml" "$@"; }
case "${1:-}" in
  up)
    (cd "$here/../../suci-server/java" && ./mvnw -B -q -DskipTests ${SUCI_MAVEN_ARGS:-} install)
    dc up -d --build
    echo "waiting for the cluster..."
    for _ in $(seq 1 90); do curl -sf http://localhost:19480/health >/dev/null && curl -sf http://localhost:19491/api/v1/health/ready >/dev/null && break; sleep 2; done
    "$0" status
    echo; echo "Console: http://localhost:19480  (suchi-dev-admin / suchi-dev-admin123)";;
  status)
    for n in 1 2 3; do
      printf 'suci-%s (localhost:1949%s): ' "$n" "$n"
      curl -sf "http://localhost:1949$n/api/v1/cluster" | python3 -c 'import json,sys; m=json.load(sys.stdin); print("epoch", m.get("epoch"), "·", ", ".join(x["node_id"] for x in m["members"]))' 2>/dev/null || echo "down"
    done;;
  stop|start) [[ "${2:-}" =~ ^[123]$ ]] || { echo "which node: 1, 2 or 3"; exit 2; }; dc "$1" "suci-$2";;
  logs) shift; dc logs -f "$@";;
  down) dc down;;
  reset) dc down -v;;
  *) sed -n '3,8p' "$0"; exit 2;;
esac
