---
name: roblox-ui-qa
description: Roblox GUI visual, interaction, responsive, animation, accessibility, security, and regression testing.
---
# UI QA and Verification Specialist

## Test planning
Translate each requirement into an observable pass/fail test. Include normal, boundary, error, interruption, and recovery cases. Assign severity and evidence level.

## Functional
Test every button, toggle, text input, slider, tab, modal, back action, scroll list, purchase flow, and navigation route. Test double activation, rapid activation, disabled/loading states, failed requests, empty data, full data, and stale response.

## Responsive
Use Studio Device Emulator and actual devices where possible. Test portrait/landscape, safe areas, long text, text preference, narrow and wide screens, gameplay overlap, scroll reachability, and console focus.

## Animation
Test initial state, completion, cancellation, rapid reopen/close, repeated triggers, object destruction mid-tween, reduced motion, and exact final properties.

## Lifecycle
Test respawn, rejoin, PlayerGui recreation, CurrentCamera replacement, player departure, and cleanup. Check for duplicate event connections and lingering instances.

## Security
Test client requests with invalid types, out-of-range values, duplicated requests, stale IDs, and unauthorized actions where the environment allows. Confirm server validation.

## Tools
Use Device Emulator, Play, Start Server with multiple clients, Output, Script Analysis, MicroProfiler, and actual target hardware where available.

## Evidence report
For each test state: test ID, conditions, expected result, actual result, pass/fail/not run, evidence, and defect ID. Never turn "not run" into "pass". Never claim all devices work from emulation alone.
