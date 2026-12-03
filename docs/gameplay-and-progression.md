# Gameplay and progression

Status: the level-based, low-violence game and family/ship objective are confirmed. The puzzle rules, touch scheme, room timing, and resource model below are the working design baseline to validate in the prototype.

This document owns the player loop, interactions, rewards, and level-design intent. The [story](story-and-world.md) owns the fiction; [technical architecture](technical-architecture.md) owns implementation boundaries and persistence; [art and animation](art-and-animation.md) owns presentation.

## Player experience

The Smallest Hoard is a sequence of compact treasure capers. The player reads a small situation, uses the dragon's abilities to change it, collects or earns treasure, and escapes. Each completed challenge moves the ship toward the family reunion.

The working session target is roughly one to three minutes per room, with no open world. This is a design estimate to test, not a required timer or a promised final campaign length. Puzzles should allow observation and thought without demanding precise platforming and real-time stealth at once.

## Core loop

1. Enter a room with a clear exit, objective, and small set of visible obstacles.
2. Observe patrols, mechanisms, and possible routes.
3. Choose movement or an interaction.
4. See the dragon perform the action and the room respond.
5. Complete the objective, gather available rewards, and reach the exit.
6. Resolve the successful attempt's rewards and show ship progress.
7. Continue to the next room or leave the session.

The hub/camp is a small place to view the ship, equipment, and story progress. It does not imply a separate farming, crafting, or base-management simulation.

## Touch and turn baseline

The proposed controls are one-finger taps: select a reachable destination to move, or select a marked object to interact. The room should communicate what can be selected and what action will occur.

The preferred prototype model is turn-based. Player actions cause defined room and guard responses; time spent examining the room does not create real-time pressure. Animation communicates those actions and responses without becoming an independent source of game rules.

The [POC rules profile](poc-rules-profile.md) now defines a concrete provisional movement/action model, guard update order and invalid-input handling for authored POC rooms. It is the shared source for those values and costs; levels must not override them silently. The final-game choices remain subject to blockout and playtesting in the [decision register](decisions-and-open-questions.md).

The camera and movement plane must be validated together in the [art plan](art-and-animation.md). A side-on room is the current proposal; free movement toward and away from the camera is not an assumed feature.

## Reusable interaction vocabulary

Two core dragon abilities and one direct-interaction category provide the initial vocabulary:

| Category | Candidate uses | Design constraint |
| --- | --- | --- |
| Warm breath | Light a furnace, warm an oven, activate a heat-driven mechanism | Express usefulness and control; it is not a lethal flamethrower. |
| Gust | Push a suitable object, turn a wind-driven mechanism, distract or briefly obstruct a guard | Make affected objects and the result readable before or during the action. |
| Direct interaction | Open a chest, collect treasure, operate a simple object, release a captive | Use consistent touch feedback and short readable performances. |

The same rules should work across multiple settings. An oven and a workshop furnace can be different story uses of the same heat interaction, rather than separate minigames.

Smoke-ring distractions, climbing, and gliding were discussed as possible extensions. They are deferred candidates, not requirements for the first proof. Each would need a demonstrated puzzle use and the appropriate animation before inclusion.

## Gentle conflict

The dragon wins through timing, routes, mechanisms, and misdirection. Example outcomes include a knight's own net catching them, a helmet slipping over their eyes, or a door temporarily blocking a patrol. Rescue and repair actions also make the character's kindness playable.

Guards create understandable obstacles rather than enemies the player must injure. Failure can be presented as a harmless capture or retreat. Exact failure triggers belong to the prototype's rule decisions; blood, graphic injury, and escalating lethal weapons are outside the intended tone.

A later champion encounter should combine familiar rules into a larger escape puzzle. It does not require a separate combat system or a conventional health-bar boss fight.

## Progression and resources

The preferred resource model protects the player's feeling of moving toward home:

| Resource or reward | Working role |
| --- | --- |
| Gold | Permanently advances ship construction after a successful level. |
| Equipment | Unlocks through milestones or help from rescued characters; optional found materials could support later additions. |
| Food | Found in levels or used for a small comfort/bonding moment at camp; an optional temporary bonus is a candidate. |

The prototype should not require a second currency, crafting inventory, hunger timer, or consumable energy system. Found materials are an optional future mechanism, not a required shop economy.

Equipment should offer protection, expression, or an alternate way to approach a room. It should not become a mandatory toll that prevents normal campaign progress. A cooking-pot helmet, padded scarf, or handmade shield are examples of the tone rather than a finalized item catalog.

Spending one gold balance on ship construction, armor, and food was considered during exploration. The preferred baseline reserves gold for the ship and avoids making ordinary care feel like postponing the family reunion. A shared spending currency or pocket-money split would require a deliberate revision and balance test before implementation; no split ratio has been selected.

The [story document](story-and-world.md#treasure-and-moral-consistency) defines suitable reward sources and ownership. The campaign should make steady progress possible through its intended sequence of levels, with optional rewards offering extra challenge rather than mandatory repeated grinding.

Final campaign totals, prices, equipment statistics, collectible tracking and challenge ratings have not been set. The [POC reward table](poc-rules-profile.md#rewards-and-chapter-milestone) supplies explicit provisional first-clear/replay eligibility and a small chapter budget for the prototype. That tuning does not establish a final campaign economy and must change through a profile revision, not an unexplained local payout in a level script.

## Ship feedback

The ship is the main long-term progress display. The player should see recognizable components appear as the journey advances, rather than rely only on a large numerical target. Component identities and their story meaning are defined in the [story arc](story-and-world.md#story-arc); exact construction thresholds are future balancing work.

A level's collection feedback should make the reward understandable, while the camp shows its permanent contribution. Any ship or equipment changes use the persistence policy in [technical architecture](technical-architecture.md#saving-and-resuming).

## Level-design guidance

Use the [Level-authoring playbook](level-authoring-playbook.md) when writing an individual room or boss specification. It owns the shared terms, measurement conventions and template; this section owns the player-experience principles those scripts should serve.

- Give each room one readable main idea and a clear completion condition.
- Introduce an interaction simply before combining it with patrols or other mechanisms.
- Reuse a small vocabulary in new arrangements. A changed layout should create a changed decision, not just a changed backdrop.
- Keep important routes, exits, guards, and interactive objects legible at normal phone size.
- Place optional treasure or rescues where they create a meaningful detour. The scoring and reward policy for those detours is still unfinalized.
- Use brief visual exchanges or story beats to connect the capers to the family and Earth friends.
- Keep animated responses short enough that repeated decisions remain pleasant. Feedback should also be understandable with sound muted.

The opening bakery premise is owned by [Story and world](story-and-world.md#opening-caper-example). Its [complete level script](levels/level_bakery_01.md) applies these principles with concrete provisional rules and a solution trace; it is not yet a playable or player-tested level.

## Failure, saving, and resuming

The authoritative rules for successful-attempt rewards, permanent progress, interrupted rooms, temporary app switches, and local saves are in [technical architecture: saving and resuming](technical-architecture.md#saving-and-resuming). Level design and UI must follow that policy rather than introduce independent checkpoints, manual save slots, or a conflicting penalty system.

## Scope boundaries and next decisions

This design starts with authored single-player rooms. Open-world exploration, multiplayer, player-created dungeons, a full life simulation, procedural endless levels, and live-service systems are outside the starting scope described in [vision and scope](vision-and-scope.md).

The [production plan](production-plan.md) defines the proof, playable slice, and potential release stages. Validate the provisional profile and the remaining optional-reward/equipment decisions in the [decision register](decisions-and-open-questions.md) before treating them as final-game rules. The first script's abstract model does not replace that playable evidence.
