# Roblox UI Test Plan

## Build identity
- Place/build revision:
- Test owner:
- Changed paths:
- Test environment:

## Preconditions and test data
- Accounts/roles:
- Inventory/currency/progression:
- Network conditions:
- Feature flags/configuration:
- Cleanup/reset procedure:

## Test cases
| ID | Priority | Preconditions | Action | Expected result | Mode/device | Result/evidence |
|---|---|---|---|---|---|---|

Include applicable cases:
- Primary journey and return path
- Back/close/cancel
- Pending, success, rejection, retry and timeout
- Empty/loading/locked/error/offline
- Invalid payload and server rejection
- Rapid/double input and duplicate requests
- Stale response after close/respawn/rebind
- Touch, mouse/keyboard and gamepad
- Compact/regular/expanded viewports
- Text expansion, localisation and safe areas
- Modal focus and focus restoration
- Motion interruption/reduced motion/low frame rate
- Audio unavailable, muted and repeated cues
- Shared-component and neighbouring-screen regression

## Runtime and diagnostics
- Studio modes used:
- Client/server or multi-client count:
- Device Emulator/physical hardware:
- Output and Script Analysis:
- Performance tools/measurements:
- Tests not available:

## Exit criteria
- No P0/P1.
- All applicable hard gates pass.
- Previously passing core behaviours remain passing.
- No new relevant errors/warnings or material regressions.
- Evidence and unverified cases recorded.
