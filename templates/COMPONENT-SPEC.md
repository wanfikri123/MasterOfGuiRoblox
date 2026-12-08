# Component Contract

Complete this before building a reusable or high-impact component. Do not add fields that do not apply; explain why they do not apply.

## Identity and preservation
- Component name / purpose / player task:
- Owner module / related screens:
- Existing behaviour and API to preserve:
- Why a shared component is justified:

## Public contract
- Props/configuration and typed data shape:
- Events/callbacks and payload types:
- State owner and authoritative source:
- Dependencies and failure boundaries:
- Navigation and focus ownership:

## Anatomy and variants
- Container/content/icon/label/feedback:
- Semantic variants:
- Layout and ZIndex contract:
- Responsive behaviour:
- Safe-area/control-zone requirements:

## States
- Idle / hover / focus / pressed / selected:
- Disabled / loading / empty / locked:
- Pending / success / warning / error / offline:
- State transition rules and invalid transitions:

## Behaviour
- Supported input modes:
- Real action and expected authoritative result:
- Debounce/idempotency/rate:
- Cancel/back/retry/recovery:
- Async request owner and stale-response invalidation:
- Purchase/server confirmation where relevant:

## Accessibility and motion
- Labels and non-colour cues:
- Keyboard/gamepad selection:
- Text scaling/localisation:
- Reduced-motion fallback:
- Tween owner/cancel/cleanup:

## Assets and rights
- Roblox asset IDs and owner/group:
- Original source and creator:
- Exact licence/version and evidence URL:
- Attribution and modifications:
- Fallback asset:

## Lifecycle and tests
- Creation/destruction/respawn owner:
- Event/tween/resource cleanup:
- Baseline and expected invariants:
- Core/edge/device/server tests:
- Performance expectations and measurement:
