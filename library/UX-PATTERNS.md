# Player-Centred UX Pattern Library

Patterns are decision aids, not mandatory templates. Adapt to genre, player task, economy, pace and input device. Preserve working behaviour unless evidence supports change.

## Navigation and information architecture

- Keep primary destinations stable; reveal secondary tools progressively.
- Preserve context on detail views; provide back/close and restore focus.
- Avoid competing navigation systems and nested modal stacks.
- Every screen needs an entry and return route.
- Compact layouts recompose navigation; do not shrink controls until unusable.

## HUD and gameplay overlays

- Persist only time-critical information.
- Group related resources; distinguish current value, delta, cap and cooldown.
- Keep critical play space clear and controls away from touch zones.
- Expand contextual details only when needed.
- Queue notifications by priority; coalesce repeated low-priority events and never cover essential controls.

## Inventory and loadout

- Expose capacity, ownership, category, selection, equipped state and comparison.
- Use stable item identity; do not reorder unexpectedly during selection.
- Handle empty, locked, full, loading, unavailable and stale-data states.
- Preserve selection/scroll context after detail/back navigation.
- Confirm destructive actions; prefer undo when safe.

## Shop and monetisation

- Disclose price/currency, quantity, contents, eligibility, limits and purchase result.
- Distinguish owned, unavailable, insufficient funds, pending, failed and cancelled.
- Only platform/server confirmation reports successful purchase.
- Never fabricate urgency, scarcity, discount, odds or rewards.
- Keep purchase action, cancellation and recovery clear; do not hide cost.

## Onboarding and tutorials

- Teach one concept when useful.
- Show, invite input, acknowledge success and allow skip/replay.
- Do not repeatedly block experienced players.
- Adapt instructions to active input.
- Avoid text walls; use concise steps and contextual guidance.

## Feedback and system status

- Acknowledge input immediately, then report authoritative completion.
- Distinguish pending, progress, success, warning, failure and retry.
- Errors explain what happened and the next action.
- Empty states explain why content is absent and offer a relevant action.
- Avoid endless spinners for unknown operations without status/cancel.

## Settings and accessibility

- Group settings by player goal and explain impact.
- Preview high-impact changes; offer reset where safe.
- Persist preferences and provide immediate feedback.
- Respect reduced motion, text/UI scaling and input preferences.
- Use visible focus, labels, non-colour status and clear contrast.

## Social, dialogue and cutscenes

- Show speaker identity, readable subtitles, timing and skip/continue.
- Keep moderation/report/block controls discoverable and non-destructive.
- Preserve critical game status during cinematic overlays.
- Do not auto-advance before players can read.

## Validation

Can a first-time player predict the next action? Can a returning player act quickly? Can they cancel and recover? Does the interface work with intended touch/gamepad/mouse, long text, compact space and network failure? Does it still fit the game's identity?
