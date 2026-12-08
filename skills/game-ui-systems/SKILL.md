---
name: roblox-game-ui-systems
description: Full Roblox game interface systems including HUD, menus, settings, maps, inventory, quests, shop, battle pass, matchmaking, social, and onboarding.
---
# Game UI Systems Specialist

## System thinking
Design full player journeys, not isolated panels. Map entry points, exit paths, navigation, state ownership, loading, empty, error, success, and confirmation states.

## HUD
Plan health, shield, stamina, mana, XP, level, currency, score, timer, objective, quest, minimap, compass, cooldown, team status, status effects, interaction prompt, and contextual controls. Show only relevant data at the right time. Preserve gameplay visibility and mobile thumb zones.

## Menus and navigation
Main menu, pause, settings, mode/map selection, character selection, lobby, matchmaking, loading, onboarding, tutorial, credits, patch notes, and social interfaces. Define back stack, modal layering, transitions, focus restoration, and persistence.

## Inventory and collection
Stable item IDs, categories, sort/filter/search, equip/unequip, locked/owned, details, rarity, preview, pagination/virtualisation, empty states, server sync, and selection preservation. Do not identify items by mutable display names.

## Commerce
Shop, bundles, product details, price, owned state, confirmation, pending state, cancellation, failure, receipt confirmation, and server-side entitlement grant. Follow current MarketplaceService documentation. Never fabricate a purchase or reward result. Avoid misleading urgency or obscured pricing.

## Settings
Group settings by task; preview changes safely; apply/reset; persist server/client settings appropriately; expose text scale, motion, audio, input, graphics, and control preferences when relevant. Explain irreversible reset actions.

## Notifications
Use priority, queueing, deduplication, expiry, dismissal, and rate control. Avoid covering controls or creating infinite stacks. Critical information must remain available beyond a transient toast.

## Live operations
Design event banners, daily rewards, quests, battle pass, leaderboards, season pages, and patch notes with clear eligibility, expiry, progress, and reward states. Keep all reward authority server-side.
