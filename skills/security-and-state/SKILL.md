---
name: roblox-ui-security-state
description: Client/server trust boundaries, authoritative UI state, remotes, purchases, inventory, rewards, stale responses, and secure interaction flows.
---
# UI State and Security Specialist

## Trust boundary
The client renders and requests. The server validates and decides consequential outcomes. UI visibility, disabled buttons, and client-side checks are not security controls.

## Server authority
Currency, inventory, rewards, wins, progression, entitlements, trades, purchases, and shared world choices must be validated and committed by server logic. Never grant these from a LocalScript.

## Remote validation
Validate type, range, ownership, distance, rate, sequence, permission, and current server state. Reject malformed, oversized, stale, duplicated, or impossible requests. Rate-limit sensitive actions. Do not leak private server data.

## UI request lifecycle
Represent idle, pending, confirmed, rejected, timeout, and retry states. Do not show final success before server confirmation. Prevent duplicate requests and handle out-of-order replies. Restore controls after both success and failure.

## Purchases
Use current MarketplaceService flows and server receipt/entitlement validation. A prompt opening is not a purchase. A client callback is not proof of ownership. Prevent duplicate grants and handle cancellation, pending, and failed states.

## State architecture
Separate server-owned data, client cache, transient presentation state, and local preferences. Use stable IDs and versioning where useful. Do not infer authoritative state from a visual label.

## Failure design
Provide clear, non-sensitive errors and recovery paths. Avoid exposing stack traces, internal IDs, or security logic to players.
