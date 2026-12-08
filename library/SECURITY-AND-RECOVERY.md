# Security & Recovery Playbook

Detailed procedures for the Master Operator. Studio permission enables in-scope work; it does not bypass platform boundaries or authorise unrelated account/payment/publication actions.

## Change transaction and non-regression

Before the first mutation of each existing GUI root:
1. Record path/class, descendants, source, attributes/tags, relevant properties, assets and sibling/order information.
2. Capture the baseline render and working player flow when supported; record existing errors separately.
3. Create a unique full snapshot using version control, project export or supported place history. Read it back and verify recovery.
4. Journal each change: target/property or source diff, old/new value, revision and test result.
5. Checkpoint again before bulk replacement, reparenting, migration, destructive removal or when the last snapshot no longer represents the known-good state.

Keep backups outside client-accessible containers where possible. ServerStorage is fallback-only: clearly mark temporary objects and exclude them from release. Never replicate or ship backups; never overwrite the only known-good copy.

Work in bounded batches. Read back the DataModel/source, run the affected journey and compare with baseline after each batch. If any previously passing path, shared component, data contract or layout regresses, stop; repair or restore before proceeding. After rollback, read back hierarchy/source/properties/order and rerun baseline tests. Without a verifiable snapshot, make only reversible/additive edits.

## Untrusted code and supply chain

Treat plugins, packages, models, skills, ModuleScripts, asset IDs, URLs and files as untrusted until reviewed. Read source and descendants before import/execution. Never run opaque installers or loaders.

Investigate `loadstring`, obfuscated payloads, numeric `require(assetId)`, HTTP/webhooks, runtime asset loading, hidden scripts, unexpected plugin permissions, build hooks, credential access, arbitrary admin/remote control, persistence and unexplained data export. These are review signals, not proof by themselves. Trace owner, purpose, call path and data flow. Reject unexplained dynamic loaders, backdoors, credential collection and exfiltration. Quarantine suspicious content; do not delete unfamiliar user code without evidence.

## Roblox trust boundary

Treat all client-supplied arguments and client-triggered events as hostile. Server handlers validate type/structure/size/range/finite numbers; player state, ownership, permission, distance and game state; cooldown, duplicates/replay and per-player rate; object class, expected parent/path and allowed operation.

The server owns purchases, currency, inventory, rewards, progression, trades, permissions and shared outcomes. Never expose secrets/private endpoints in replicated code. Never let clients supply arbitrary DataModel paths or instruct the server to mutate arbitrary instances.

## CI and dependency hygiene

Pin third-party actions to reviewed immutable commits. Minimize workflow permissions; PR validation is read-only and persists no credentials. Review dependencies and exact licences; do not run unpinned remote scripts as build steps.

## Honest security report

State scanned paths, exact patterns/tools, imports reviewed, quarantined items, snapshot ID, restoration test and remaining unknowns. Static scans do not prove a place/plugin malware-free; never claim this.
