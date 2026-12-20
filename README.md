---
# Copyright (c) 2026 Ashutosh Sinha. All rights reserved. Sūci Platform. Proprietary: see LICENSE.
product: Sūci Platform
summary: The index of the Sūci platform. Its repositories, their versions and build order, and the scripts that clone and build them.
slogan: Every answer has a Call Number.
build-order: [suci-tools, suci-lake, suci-server]
licence: proprietary (LICENSE)
---

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="brand/suci_platform-logo.svg"><img src="brand/suci_platform-logo-light.svg" alt="Sūci" width="330"></picture></p>

# Sūci

**Every answer has a Call Number.** *Find it. Prove it.*

**Sūci** (सूचि: index, catalogue, a needle) is a knowledge platform for regulated banks. It organises an enterprise's knowledge like a
grand library. Every document, fact and graph lives at a **Call Number**: a directory path that carries its access rules. Every Edition is
immutable. Every answer is grounded claim by claim, authorised for its reader, signed with an **Answer Receipt**, and can be replayed for a
regulator years later. Sūci is built to meet or exceed EU, US and Canadian banking regulation.

- [Product document](https://github.com/suci-platform/suci-docs/blob/main/product/Suci_Product_Document.md): vision, features, competitive analysis, requirements, architecture, roadmap.
- [Sprint plan](https://github.com/suci-platform/suci-docs/blob/main/product/Suci_Sprint_Plan.md): Sprint 0 to Sprint 36, Release 1 to Release 5.

## Repositories

| Repository | What | Language | Version | State |
|---|---|---|---|---|
| [suci-docs](https://github.com/suci-platform/suci-docs) | Product document, sprint plan, figures, logo | Markdown | — | — |
| [suci-tools](https://github.com/suci-platform/suci-tools) | Shared, domain-free Java utilities | Java 25 | 0.2.0 | ported from Drishti Tools 1.3.0 (seeded from 1.1.0) |
| [suci-lake](https://github.com/suci-platform/suci-lake) | Immutable open lakehouse library (Delta, Iceberg, files, PostgreSQL, Aerospike) | Java 25 + Python | 0.2.0 | ported from Drishti Lake 0.10.0 (seeded from 0.9.4) |
| [suci-server](https://github.com/suci-platform/suci-server) | The back end: directory, ingestion, query, graph, trust, records, MCP | Java 25 | 0.1.0-SNAPSHOT | skeleton |
| [suci-ui](https://github.com/suci-platform/suci-ui) | FastAPI back-end-for-frontend, Rachana Sutras, Drishti Elements | Python | 0.1.0.dev0 | skeleton |
| [suci-ml](https://github.com/suci-platform/suci-ml) | Stateless model workers over gRPC | Python | 0.1.0.dev0 | skeleton |
| [suci-packs](https://github.com/suci-platform/suci-packs) | Regulatory Readiness Packs (EU, US, Canada) | YAML + Python | 0.1.0.dev0 | skeleton |
| [suci-testdata](https://github.com/suci-platform/suci-testdata) | Test ontology (with ERM), Bank of Example, golden scenarios, sources, scale generator | Python | 0.1.0.dev0 | new |

`platform.yaml` lists them in build order.

## Compatibility

| Sūci Server | Sūci Lake | Sūci Tools | JDK | Python | Drishti Rachana (UI) |
|---|---|---|---|---|---|
| 0.1.0-SNAPSHOT | 0.2.0 | 0.2.0 | 25 | 3.12+ | v1.6.1 |

The Java products build against each other's **release tags**, never a branch: **Sūci Tools → Sūci Lake → Sūci Server**. Sūci has its own
lake and its own tools library, so no Drishti artifact is on any Sūci class path; the server's build enforces this. The UI *uses*
Drishti Rachana and Drishti Elements, from their release tags, for its look and feel.

## Clone and build

**Java builds use Maven only** (ADR-017). Each Java repository has `java/pom.xml` and the Maven wrapper `java/mvnw` (Maven 3.9.12).
No Gradle, Ant or Bazel.

```bash
git clone https://github.com/suci-platform/suci-platform.git
suci-platform/clone_all.sh                 # clones the other repositories beside it
python3 suci-platform/build_all.py         # Tools -> Lake -> Server (JDK 25), then the Python repositories (uv)
```

## The 3-node cluster kit

`cluster-kit/kit.sh up` starts three Sūci Servers on one PostgreSQL and one lake, and a console that knows all three, on one machine
([cluster-kit/README.md](cluster-kit/README.md)). Stop a node and watch the console carry on.

## Tools

| Script | Purpose |
|---|---|
| `tools/seed_from_drishti.py` | Sprint 0: copied Drishti Tools and Drishti Lake code into Sūci and renamed it (packages, groups, names, Java 25) |
| `tools/repo_brand.py` | writes a repository's `brand/` files from the Sūci logo (proposal F, Books in a DAG) |

## Licence

Proprietary. All rights reserved. See [LICENSE](LICENSE).
