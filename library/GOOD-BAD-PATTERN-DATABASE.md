# Good / Bad GUI, UX and Motion Pattern Database

Contextual diagnostics, not universal templates. Good means fit-for-purpose, usable, maintainable, rights-cleared and evidence-backed.

## GUI
| ID | Bad | Better | Test |
|---|---|---|---|
| GUI-01 | Competing focal panels | One task-first focal region | Identify primary action |
| GUI-02 | Random gaps/baselines | Shared spacing rhythm | Compare repeated elements |
| GUI-03 | Hierarchy only by size | Position, contrast, grouping, wording | Inspect scan order |
| GUI-04 | Glow hides weak structure | Works without decoration | Toggle effects |
| GUI-05 | Same card for unrelated data | Reuse shared anatomy/behaviour only | Compare contracts |
| GUI-06 | Mixed icons/ambiguous emoji | Coherent family and labels | Final-size check |
| GUI-07 | Translucent panel unreadable | Contrast on real scenes | Bright/dark capture |
| GUI-08 | Clip under insets | Safe-area layout | Device profiles |
| GUI-09 | Only offsets or scale | Relative layout plus bounds | Resize extremes |
| GUI-10 | Tiny desktop-only targets | Native-size/touch affordance | Measure hitboxes |
| GUI-11 | Fake stats/prices | Truthful data | Trace values |
| GUI-12 | Placeholder art | Fit/provenance/fallback | In-game crop |

## UX
| ID | Bad | Better | Test |
|---|---|---|---|
| UX-01 | Dead control | Real action or disabled state | Execute all |
| UX-02 | Hover only | Focus/press/touch/gamepad | No mouse |
| UX-03 | Mouse-only activation | Activated/input abstraction | Touch/gamepad |
| UX-04 | No loading/error/retry | Explicit state/recovery | Force latency |
| UX-05 | False progress | Measured/indeterminate | Trace value |
| UX-06 | Hidden cost/fake urgency | Explicit price/eligibility | Purchase path |
| UX-07 | Modal loses focus | Back/close/focus restore | Nested views |
| UX-08 | Excess navigation | Stable destinations | Map routes |
| UX-09 | No recovery | Safe next action | Simulate failure |
| UX-10 | Colour-only status | Text/icon/shape | Grayscale |
| UX-11 | Modal traps input | Scoped capture | Before/during/after |
| UX-12 | One viewport only | Responsive reflow | Resize/text growth |

## Motion
| ID | Bad | Better | Test |
|---|---|---|---|
| MOT-01 | Everything animates | Meaningful changes only | Static comparison |
| MOT-02 | Hidden loops continue | Pause/cleanup on hide | Hide/reopen |
| MOT-03 | Linear press without reason | Contextual easing | Timing |
| MOT-04 | Linear banned globally | Linear for progress/rotation | Semantics |
| MOT-05 | Stale callback | Cancel/generation guard | Rapid retrigger |
| MOT-06 | Focus/hitbox lags | Visual/input sync | Mid-transition |
| MOT-07 | Cancelled counts complete | Check PlaybackState | Cancel |
| MOT-08 | Bounce every button | Subtle common response | Repeat |
| MOT-09 | Audio/haptic spam | Sparse optional cues | Mute |
| MOT-10 | Reduced motion incomplete | Preference-aware fallback | Live change |

## Engineering / assets / QA
| ID | Bad | Better | Test |
|---|---|---|---|
| ENG-01 | Position fights layout | Layout owns geometry | Resize |
| ENG-02 | Universal ScreenGui defaults | Lifecycle-specific choice | Respawn |
| ENG-03 | CanvasGroup per card | Bounded group/profile memory | Memory |
| ENG-04 | Tween fights AutoButtonColor | Single visual owner | Hover/press |
| ENG-05 | No strict typing/cleanup | Typed contracts/teardown | Lint/compile/destroy |
| ENG-06 | Deprecated waits/unbounded loops | Event-driven/bounded | Exit/CPU |
| ENG-07 | Server trusts UI | Server validates authority | Forged request |
| ENG-08 | Connections survive close | Cleanup owner | Reopen |
| ASSET-01 | Free implies commercial rights | Verify exact licence | Source check |
| ASSET-02 | ID lacks provenance | Owner/source/fallback | Metadata |
| QA-01 | Builder self-approves | Evidence-first judges | No score-first |
| QA-02 | One screenshot is full proof | Render/interaction/device/regression | Evidence levels |
| QA-03 | Redesign breaks old flow | Baseline/regression | Replay |
| QA-04 | AI authored means low quality | Observable craft/rights/impact | Concrete defect |

Each finding records ID, exact path/state, evidence, severity, player impact, cause/hypothesis, smallest repair and retest. Explain contextual exceptions.
