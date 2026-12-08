# Security, Change Transactions and Recovery

Studio permission enables in-scope work; it does not bypass platform boundaries or authorise unrelated account, purchase or publication actions.

## Change transaction

Before the first mutation of each existing GUI root:
1. Record exact path/class, descendants, source, attributes/tags, properties, assets and sibling/order information.
2. Capture baseline render and working player journey when supported; record pre-existing errors.
3. Create a unique full snapshot using version control, project export or supported place history; read it back and verify recovery.
4. Journal every change: target/property or source diff, old/new value, revision and test result.
5. Create another full checkpoint before bulk replacement, reparenting, migration, destructive removal or when the last snapshot no longer represents the known-good state.

Keep backups outside client-accessible containers where possible. ServerStorage is fallback-only: label temporary objects, exclude them from release and never replicate/ship them. Never overwrite the only good copy.

Work in bounded batches. Read back DataModel/source, run affected journeys and compare with baseline after each batch. If a previously passing path, shared component, data contract or layout regresses, stop; repair or restore before proceeding. After rollback, read back hierarchy/source/properties/order and rerun baseline tests. Without a verifiable snapshot, make only reversible/additive edits.

## Untrusted code and supply chain

Treat plugins, packages, models, skills, ModuleScripts, asset IDs, URLs and files as untrusted until reviewed. Read source and descendants before import/execution. Never run opaque installers or loaders.

Investigate loadstring, obfuscated payloads, numeric require(assetId), HTTP/webhooks, runtime asset loading, hidden scripts, unexpected plugin permissions, build hooks, credential access, arbitrary admin/remote control, persistence and unexplained data export. These are review signals, not proof by themselves. Trace owner, purpose, call path and data flow. Reject unexplained dynamic loaders, backdoors, credential collection and exfiltration. Quarantine suspicious content; do not delete unfamiliar user code without evidence.

## Roblox trust boundary

Assume client-supplied arguments and client-triggered events can be fabricated, replayed or spammed. Server handlers validate type/structure/size/range/finite numbers; player state, ownership, permission, distance and game state; cooldowns, duplicates/replay and per-player rate; object class, expected parent/path and allowed operation.

The server owns purchases, currency, inventory, rewards, progression, trades, permissions and shared outcomes. Never expose secrets/private endpoints in replicated code. Never let clients supply arbitrary DataModel paths or instruct the server to mutate arbitrary instances. Client-side cooldowns improve UX but are not security.

## CI and dependencies

Pin third-party workflow actions to reviewed immutable commits. Minimise workflow permissions; PR validation is read-only and persists no credentials. Review dependencies and exact licences. Do not run unpinned remote scripts as build steps.

## Honest security report

State scanned paths, patterns/tools, imports reviewed, quarantined items, snapshot ID, restore test and remaining unknowns. Static scans do not prove a place/plugin malware-free; never claim such a guarantee.
