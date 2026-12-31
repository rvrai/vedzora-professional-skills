---
name: game-interface-and-accessibility
description: "Design clear game menus, heads-up displays, nonviolent gameplay controls and accessible keyboard/controller/touch navigation."
---

# game interface and accessibility

## Workflow
1. Identify game genre, platform, player needs, input devices and essential gameplay information. Separate pause/settings from real-time status, and keep essential cues near relevant action without obstructing play.
2. Choose layout based on screen size, safe areas, localization and TV viewing distance. Use appropriate focus paths, selected/current state, legibility and icon labels. Do not hide required input hints behind hover.
3. Abstract actions from physical buttons, support remapping where feasible, verify controller disconnect and keyboard/touch fallback. Provide hold/toggle options where relevant; vibration and audio are supplementary cues, not sole information.
4. Offer adjustable text, motion, volume/feedback, color distinctions with noncolor cues, pause and difficulty assistance when compatible with genre. Ensure saved settings apply correctly.
5. Test first-run onboarding, gameplay and menu navigation, controller-only, alternate devices, focus loss and resolution/aspect changes. Confirm input hints update after device switch without interrupting play.
## Example
In a peaceful garden puzzle, show remaining water and seeds in stable HUD with icon + label/count, provide pause/settings via button and controller, and offer reduced decorative motion plus audio toggles.
## Review
Designer supplies HUD hierarchy, menu map and state matrix; senior reviews focus order and cognitive load; developer tests input mapping, persistence and actual device behavior. Avoid claiming universal game accessibility merely from web checklist.

## References
- [Godot stable UI guide](https://docs.godotengine.org/en/stable/tutorials/ui/)
- [Godot controller and gamepad guidance](https://docs.godotengine.org/en/stable/tutorials/inputs/controllers_gamepads_joysticks.html)
