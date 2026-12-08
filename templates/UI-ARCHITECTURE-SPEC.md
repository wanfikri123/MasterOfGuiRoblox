# UI Architecture Specification

## Project context
- Place/build revision:
- Genre / visual thesis:
- Target platforms and input modes:
- Existing framework/conventions:
- Scope and preserve list:

## Screen map
| Screen | Root/path | Trigger | Owner | Data source | Navigation | States | Devices |
|---|---|---|---|---|---|---|---|

## Component graph
- Shared primitives:
- Shared patterns:
- Screen-specific components:
- Dependency direction:
- Ownership/lifecycle:
- Avoided duplication:

## State and data contracts
| Data/state | Authority | Type/shape | Update path | Failure/stale policy |
|---|---|---|---|---|

## Client/server boundaries
- Remotes and operations:
- Typed payloads and bounds:
- Server preconditions:
- Rate/idempotency:
- Success/rejection response:

## Layout and input
- ScreenGui/SurfaceGui/BillboardGui/ViewportFrame selection:
- Safe area/ScreenInsets:
- Responsive profiles:
- Focus/selection:
- Modal and DisplayOrder rules:

## Motion and asset system
- Motion roles/property owners:
- Cancellation and lifecycle:
- Reduced-motion fallback:
- Asset provenance/licence:
- Fallbacks:

## Risk and migration
- Shared dependencies affected:
- Data/API compatibility:
- Snapshot IDs:
- Rollback plan:
- Regression routes:

## Acceptance
- Required screenshots/states:
- Runtime/client/server tests:
- Device/input matrix:
- Security/performance checks:
- PASS / REVISE / BLOCK criteria:
