# Game UX Pattern Library

Use these as decision patterns, not mandatory templates. Adapt to genre, player intent, device and game economy.

## Navigation
- Keep primary destinations stable and limited; use progressive disclosure for secondary tools.
- Preserve context when opening a detail view; provide clear back/close and restore focus.
- Avoid multiple competing navigation systems on the same screen.
- Mobile: collapse secondary navigation deliberately; do not shrink desktop navigation until unusable.

## HUD
- Show only time-critical information persistently.
- Group related resources; distinguish current value, change and cap.
- Keep HUD away from touch controls, safe areas and central play space.
- Allow contextual expansion for detailed stats/objectives.

## Inventory and loadout
- Make capacity, category, selection, ownership, equipped state and item comparison obvious.
- Use stable item identity; do not reorder unexpectedly while a player is selecting.
- Handle empty, locked, full, loading and unavailable states.
- Confirm destructive actions; support undo when feasible.

## Shop and monetisation
- Clearly disclose price/currency, quantity, contents, eligibility and purchase result.
- Distinguish owned, unavailable, insufficient funds, pending and failed states.
- Never simulate a successful purchase before server/platform confirmation.
- Avoid deceptive urgency, obscured costs, false scarcity or misleading buttons.
- Provide a clear cancellation and recovery path.

## Confirmation and destructive actions
- Confirm only high-impact or irreversible actions; avoid confirmation fatigue.
- State the consequence in plain language; label actions by outcome, not vague "OK".
- Make cancel safe and easy. For undoable actions, prefer undo over repeated dialogs.

## Onboarding and tutorials
- Teach one concept at a time at the moment it becomes useful.
- Demonstrate, invite input, confirm success and allow skip/replay.
- Do not block experienced players with repeated mandatory tutorials.
- Adapt instructions to current input device.

## Feedback and system status
- Acknowledge input immediately, then report authoritative completion.
- Distinguish progress, success, warning, failure and retry.
- Errors explain what happened and what the player can do next.
- Empty states explain why content is absent and provide a next action.

## Settings and accessibility
- Group settings by player goal; describe impact before changing.
- Preview high-impact changes and provide reset-to-default.
- Persist preferences appropriately and respect reduced motion/text scaling.
- Use labels, focus indicators, non-colour cues and input parity.

## Social, dialogue and cutscenes
- Show speaker identity, readable subtitles, timing and skip/continue affordances.
- Keep chat moderation/report flows clear and non-destructive.
- Never conceal critical game state behind a cinematic overlay.

## Validation questions
Can a new player predict the next action? Can a returning player act quickly? Can the player recover from error? Does the UI remain usable with touch/gamepad, long text, low resolution and network failure?
