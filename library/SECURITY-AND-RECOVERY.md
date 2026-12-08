# Security & Recovery Playbook

Detailed procedures for the Master Operator. Studio permission enables in-scope work; it never bypasses platform boundaries or authorises unrelated account/payment/publication actions.

## Change transaction

**Before first mutation of each existing GUI root in a task:**
1. Record exact path, class, descendants, source, attributes/tags, relevant properties, asset references and sibling/order information.
2. Capture baseline render/state when supported.
3. Create a unique full snapshot using external version control/project export or supported place version history. Verify the snapshot by reading it back.
4. Append a small delta journal for every subsequent change: target/property or source diff, old value, new value, time/revision and test result.
5. Create a new full checkpoint before bulk replacement, reparenting, migration, destructive removal or when the previous snapshot no longer represents the known-good state.

Keep backups outside replicated/client-accessible containers where possible. ServerStorage is fallback-only: mark temporary backup objects clearly, exclude them from release, and never place them in ReplicatedStorage, StarterGui or PlayerGui. Protect backup files like source code. Never overwrite the only known-good copy.

Use bounded batches. After each batch, read back the DataModel/source, run the affected path and inspect results. On regression, stop, restore hierarchy/source/properties/order from the verified snapshot, read back the restored state and re-run the baseline test. If no verifiable backup exists, make only reversible/additive edits.

## Untrusted code and supply chain

Treat plugins, packages, models, skills, ModuleScripts, asset IDs, URLs and files as untrusted until reviewed. Read source and descendants before import/execution. Do not execute opaque installers or loaders.

Investigate: `loadstring`, obfuscated/encoded payloads, numeric `require(assetId)`, remote HTTP/webhooks, runtime asset loading, hidden scripts, unexpected plugin permissions, build hooks, credential access, arbitrary admin/remote control, persistence and unexplained data export. These are review signals, not identical proof of malware. Trace owner, purpose, call path and data flow. Reject unexplained dynamic loaders, backdoors, credential collection and exfiltration. Quarantine suspicious content safely; do not delete unfamiliar user code without evidence.

## Roblox trust boundary

Treat every client-supplied argument and client-triggered event as hostile. Server handlers validate:
- type, structure, size, range and finite numeric values;
- player state, ownership, permission, distance and current game state;
- cooldowns, duplicate/replay requests and per-player rate;
- object class, expected parent/path and allowed operation.

The server owns purchases, currency, inventory, rewards, progression, trades, permissions and shared outcomes. Never expose secrets or private endpoints in client/replicated code. Never let a client provide an arbitrary DataModel path or instruct the server to mutate arbitrary instances.

## CI and dependency hygiene

Pin third-party actions to reviewed immutable commits. Keep workflow permissions minimal; PR validation needs read-only access and no persisted credentials. Review dependencies and exact licenses; do not use unpinned remote scripts as build steps.

## Honest security report

State scanned paths, exact patterns/tools, reviewed imports, quarantined items, snapshot ID, restoration test and remaining unknowns. A static scan is not proof of a malware-free place; never make that guarantee.
