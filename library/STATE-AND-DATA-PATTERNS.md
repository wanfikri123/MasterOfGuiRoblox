# UI State and Data Patterns

Prevent UI from becoming a second, conflicting source of game truth.

## State ownership

- **Server-authoritative:** currency, inventory, purchases, rewards, progression, permissions and shared outcomes.
- **Client presentation:** open/closed state, selected tab, local focus, temporary hover, animation and non-persistent view filters.
- **Replicated read model:** server-approved state the client may display but not author.
- **Optimistic state:** temporary pending feedback only; always reconcile with authoritative confirmation.

One fact has one source of truth. Do not mirror authoritative values into uncoordinated client variables.

## Explicit state machines

Represent important flows explicitly. Example purchase view:
Closed → Ready → Submitting → Confirmed
                          ↘ Rejected / TimedOut
Confirmed/Rejected → Closed

Define legal transitions, exit rules, retry/idempotency and behaviour when the screen closes during a request. Never transition to Confirmed because a button was pressed or an animation finished.

## Data contract

For each source document owner/authority, type/shape/max size, initial/loading/empty/error states, update event and ordering assumptions, staleness/version policy, permission/privacy and retry behaviour.

Validate remote payloads on the server. Never accept client-supplied price, ownership, reward amount or arbitrary instance path.

## Async and race safety

- Associate requests with a screen/session generation or cancellation token.
- Before applying a response, ensure the screen is open and the request is current.
- Ignore stale responses after newer requests, close, respawn or rebind.
- Prevent duplicate submissions with in-flight state and server idempotency where possible.
- Handle timeout/rejection visibly; do not spin forever.
- Use bounded retry/backoff only when safe.

## Lifecycle

Each controller owns its RBXScriptConnections, tweens, temporary Instances and async tasks. On destroy: invalidate pending work, disconnect events, cancel tweens, destroy owned objects and release references. Never destroy shared assets or objects owned by another controller.

## Failure UX

Explain the failure in player language, preserve safe input, offer a valid recovery path and avoid revealing internal secrets. Logs may contain diagnostics but never credentials/private tokens.
