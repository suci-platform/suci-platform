<!-- Copyright (c) 2026 Ashutosh Sinha. All rights reserved. Sūci Platform. Proprietary: see LICENSE. -->
# The 3-node cluster kit

Three Sūci Servers on one PostgreSQL and one lake, and a console that knows all three: the cluster of ADR-022 on one machine, to see
it work and to break it on purpose. For development and demonstrations, not production (its secrets are published with it).

Needs Docker with Compose, JDK 25, and the repositories cloned beside `suci-platform` (`clone_all.sh`).

```bash
./kit.sh up          # builds the server jar and both images, starts everything; http://localhost:19480
./kit.sh status      # the cluster map as each node sees it
./kit.sh stop 1      # stop suci-1: the console carries on through the others and shows the change within seconds
./kit.sh start 1     # it rejoins
./kit.sh down        # stop (keeps the database and lake);  ./kit.sh reset  also removes them
```

Sign in as **`suci-dev-admin`** / **`suci-dev-admin123`**: the first node to start creates it, once (development profile).

| Service | Address on this machine | Inside the kit |
|---|---|---|
| Console | http://localhost:19480 | `console:19480` |
| suci-1, suci-2, suci-3 | http://localhost:19491, 19492, 19493 | `suci-N:19490` |
| PostgreSQL | not published | `postgres:5432`, database `suci`, built from `suci-server/db/suci-schema.sql` |

All of them read the same two settings files (`settings/kit.ini`, `settings/secrets.ini`) exactly as an installation does: the servers
take the `suci.*`, `db.*` and `lake.*` keys, the console the `console.*` keys. Each node's id and address come from its environment.

What it shows:
- **Membership:** each node beats in the database and gossips; `status` shows every node's view and its epoch.
- **Failover:** the console balances requests across the live nodes, skips a dead one at once and refreshes its map when any answer
  carries a newer `Suci-Cluster-Epoch`; the top bar names the node that answered and how many are live.
- **One of everything that must be unique:** the development administrator is created once, however many nodes start together.

### Keys

The three servers share a `keys` volume (`/var/lib/suci/keys`): the development master key of the `dev-local` key ring, which every node
needs to open what another sealed, and each node's own signing key (`signing-suci-1.key`...). `./kit.sh reset` removes it with the rest.
A real installation keeps master keys in the bank's KMS or HSM.

