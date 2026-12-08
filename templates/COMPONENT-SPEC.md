# Component Specification

## Identity
- Name / purpose / player task:
- Owner / module / related screens:
- Existing behaviour to preserve:

## Contract
- Public API and state inputs:
- Events/callbacks and payload types:
- Authoritative data source:
- Navigation/focus ownership:
- Dependencies and lifecycle owner:

## Anatomy and variants
- Container/content/icon/label/feedback:
- Size/emphasis/theme/device variants:
- Layout, safe-area and ZIndex rules:

## States and behaviour
- Idle/hover/focus/pressed/selected/disabled:
- Loading/empty/locked/success/error/offline:
- Real action and expected result:
- Pending/reject/cancel/retry:
- Debounce/idempotency/race handling:
- Cleanup on close/respawn/destroy:

## Quality
- Responsive/reflow and text/localisation:
- Accessibility/non-colour cue/reduced motion:
- Assets, source, creator, exact licence, attribution:
- Failure handling and logs:
- Performance expectations and measurement:

## Acceptance and regression tests
- [ ] Baseline captured; existing behaviour listed
- [ ] Core path and actual action
- [ ] Invalid/empty/loading/error/retry/cancel
- [ ] Double/rapid input and stale response
- [ ] Touch, mouse/keyboard and gamepad as applicable
- [ ] Compact/expanded viewports and text expansion
- [ ] Respawn/re-entry/cleanup
- [ ] Client/server validation where relevant
- [ ] No new errors/warnings; saved state read back
- [ ] Previously passing behaviours still pass
