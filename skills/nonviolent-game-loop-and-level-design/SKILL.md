---
name: nonviolent-game-loop-and-level-design
description: "Design safe nonviolent puzzle, simulation, exploration or educational games with meaningful loops, fair progression and testable balance."
---

# nonviolent game loop and level design

## Workflow
1. Define target player, learning or entertainment outcome, core verb (grow, explore, organize, solve, construct), constraints, win/loss semantics and session length. Avoid exploitative monetization or manipulative reward loops.
2. Prototype one loop: observe, make meaningful decision, act, receive feedback, reflect/retry. Use simple rules before content scale; choose deterministic or seeded randomness depending on experience. Make state transitions explicit.
3. Design tutorial through small tasks; successively introduce one variable and mix known rules. Balance difficulty with qualitative player observation and measurable completion time, hint use, retries and accessibility. Don't conflate longer play with satisfaction.
4. Plan levels around navigation, affordances and gradual complexity. Ensure fair reset/undo, pause and recoverability. Respect privacy, age suitability, and avoid collecting unnecessary player data.
5. Implement a small vertical slice with original/licensed assets; test win, loss, restart, save/restore, repeated inputs and invalid state. Review accessibility settings and mobile/controller support.
## Example
Garden irrigation puzzle: rotate channel tiles to water seedlings, limited moves optional, undo and hints available. New levels introduce forks after basic channel logic; measure confusion and completion, not monetization pressure.
## Review
Designer creates rule sheet and level diagrams; senior challenges meaningful choices and fair feedback, evaluator observes playtest without leading participants. Technical reviewer verifies transitions and saved progress. Do not supply weapon construction or attack mechanics; scope is peaceful games.

## References
- [Godot signals](https://docs.godotengine.org/en/stable/getting_started/step_by_step/signals.html) — event-driven state patterns.
- [Godot stable UI guide](https://docs.godotengine.org/en/stable/tutorials/ui/)
