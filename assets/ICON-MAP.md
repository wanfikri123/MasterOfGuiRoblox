# Semantic Icon Map

Use one icon family per product surface. Suggested Tabler icon names are identifiers, not bundled image files. Download SVGs from the official source, preserve the MIT notice, rasterise/upload through approved Roblox workflows and record asset IDs in the registry.

| Meaning | Suggested Tabler icon | UX note |
|---|---|---|
| Home | `home` | Primary destination |
| Back | `arrow-left` | Include a text label if context is ambiguous |
| Close | `x` | Do not confuse with delete |
| Settings | `settings` | Stable placement |
| Search | `search` | Provide empty/no-results states |
| Inventory | `backpack` | Show capacity/selection |
| Equipment | `shield` or `swords` | Match game context |
| Currency | `coins` | Pair with numeric value and currency name |
| Shop | `shopping-bag` | Display cost and ownership |
| Premium | `crown` | Never imply owned status |
| Quest | `scroll-text` | Show progress and reward |
| Map | `map` | Support controller focus |
| Party | `users` | Show member count/state |
| Friends | `user-round-plus` | Clarify invite action |
| Chat | `message-circle` | Include moderation/report routes |
| Notifications | `bell` | Distinguish unread count |
| Help | `circle-help` | Provide actionable help |
| Info | `info` | Non-critical explanation |
| Confirm | `check` | Use clear action text |
| Warning | `alert-triangle` | Pair with explanation |
| Error | `alert-circle` | Include recovery |
| Delete | `trash-2` | Destructive styling and confirmation |
| Lock | `lock` | Explain unlock requirement |
| Unlock | `lock-open` | State resulting access |
| Play | `play` | Primary start action |
| Pause | `pause` | Preserve state |
| Sound | `volume-2` | Reflect actual setting |
| Muted | `volume-x` | Reflect actual setting |
| Loading | `loader-2` | Prefer determinate progress if available |
| External link | `external-link` | Explain leaving the current surface |

## Rules
- Test silhouette recognition at actual display size.
- Keep stroke weight, optical size and alignment consistent.
- Do not use icons alone for ambiguous, high-impact or destructive actions.
- Provide text alternatives for screen-reader/assistive contexts where supported.
- Never ship a placeholder icon because the intended asset is missing.
