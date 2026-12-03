# Level-authoring playbook

**Status:** proposed authoring contract, added **2026-12-03**, exercised by the first [Bakery Caper script](levels/level_bakery_01.md). The remaining inline examples are design drafts. Abstract rule verification is separate from playable validation.

This document owns the shared authoring vocabulary, measurement conventions, level-specification template, boss extension and authoring review process. It connects the existing design to future individual level scripts.

## Purpose and boundaries

A **level script** here is a human-readable specification of a playable situation: who is present, what the player can do, what changes, how the room ends and how it is presented. It includes the necessary story beats, but is more than dialogue or a list of cinematic shots.

Later, a developer can translate it into authored level data and reusable Godot behaviors. This playbook is not an executable scripting language, a content loader, a JSON schema or a requirement to write a unique engine script for every room. Choose the simplest runtime representation after the mechanics prototype establishes what it needs.

| Existing specification | What a level author inherits |
| --- | --- |
| [Gameplay and progression](gameplay-and-progression.md) | Allowed abilities, turn/movement rules once resolved, conflict, economy and progression |
| [Story and world](story-and-world.md) | Cast, continuity, treasure ownership, tone and the journey's purpose |
| [Technical architecture](technical-architecture.md) | Rule/presentation separation, reusable definitions, completion transactions and persistence |
| [Art and animation](art-and-animation.md) | Camera, framing, reusable assets and animation capabilities |
| [Audio](audio.md) | Cue and music treatment, synchronization and sound-off readability |
| [Production plan](production-plan.md) | The amount of content and new work appropriate to the current milestone |

A level references those decisions instead of creating its own movement, reward or save rules. A new mechanic is a shared-design change to evaluate, not an unexplained exception hidden in one room.

## Shared vocabulary

| Term | Meaning in a level specification |
| --- | --- |
| Campaign | The connected journey and its permanent progression. |
| Region | A visual/content grouping that can share a scenery kit. It is not automatically a separate game system. |
| Chapter | A narrative grouping. Full-campaign chapter and region counts or boundaries are not yet fixed; the POC uses the bounded mapping in the production plan. |
| Level / room | The playable unit loaded from an initial state and completed as one attempt. Use these as synonyms in the current small-room design. |
| Attempt | One playthrough from that initial state until completion, retry or interruption that requires a restart. |
| Entity | Any referenced room object: actor, mechanism, prop, collectible, goal or exit. |
| Actor | A character that can act or respond: the dragon, a guard, a helper or a champion. Prefer this term to the ambiguous word “unit.” |
| Type / archetype | A reusable definition of appearance and/or behavior. Different actor instances can share a type. |
| Instance | One placed entity with its own stable ID and initial state, such as `guard_a`. |
| Role | Why an actor is present in the story or encounter. “Antagonist,” “helper” and “boss” are roles, not automatically separate runtime classes. |
| Mechanism | An interactive object whose state affects the puzzle, such as an oven, lever or gate. Decorative props need not be mechanisms. |
| Action | A player or actor operation recognized by the shared rules, such as movement, warm breath, gust or direct interaction. |
| Turn | A logical rule-resolution unit. Its relationship to movement distance and actor responses is still an open gameplay decision. |
| Beat | A short narrative or presentation moment, such as a glance, reaction or line. A beat does not implicitly consume a turn. |
| Encounter | A related challenge within a room. A boss encounter can contain several phases while remaining one level. |
| Phase | An attempt-local encounter state that changes what is possible or signaled next. It is not a checkpoint or separate completion. |
| Objective | A required outcome. An optional goal must be labeled separately and excluded from required completion unless explicitly redesigned. |
| Trigger / condition / effect | What event is observed, what must be true, and what logical state change follows. |
| Presentation cue | Animation, sound, text, camera or effects that communicate a resolved event. It does not independently decide the outcome. |

Use the cast roles in [Story and world](story-and-world.md#cast). Do not turn a generic guard instance into a new named story character unless the narrative actually needs one. A prince can appear in a dialogue beat without requiring a new combat system or boss actor type.

The [POC scope](production-plan.md#three-level-poc-scope) assigns its campaign slice, region, chapter and level roles. These labels describe narrative and visual context; they do not require a fixed campaign → region → chapter hierarchy or separate systems for each grouping.

## IDs, characters and reusable definitions

Use stable, readable IDs for authored content. The following naming convention is proposed for specifications; it does not claim that matching assets or classes already exist:

- Level: `level_bakery_01`.
- Entity instances within that level: `dragon`, `guard_a`, `oven_a`, `chest_a`, `exit_a`.
- Reusable type references: descriptive names such as `hatchling`, `patrol_guard` or `oven`; mark missing definitions as requests.
- Rules and beats: unique local IDs such as `oven_lure` and `guard_notices_bread`.
- Reward reference: a stable campaign-scoped key such as `level_bakery_01.main_reward`, with eligibility/value owned by progression design.

Keep display names and dialogue separate from IDs. A character can be renamed without invalidating level references or save records. A type is a reusable recipe; an instance is one actor in this room; a story character is a narrative identity that may recur across rooms.

For every actor, specify its role, type/behavior reference, starting position, starting state and allowed interactions. For every mechanism, specify its initial state, accepted actions, resulting state and visible feedback. Record what is reused and what is missing before treating a level as ready for implementation.

## Measurement and timing conventions

| Quantity | Authoring convention |
| --- | --- |
| Position and route | Use named logical locations and their connections during drafting. Later bind them to the shared navigation representation chosen by gameplay. |
| Distance and range | Reference the chosen rules profile: reachability, interaction range and detection range must have named units. Do not write an unexplained “range: 3.” |
| Gameplay time | Use turns or resolved actions only where the shared rules define them. Do not assume one tap, tile, route or second equals one turn. |
| Animation/audio time | Use seconds or clip/cue references for presentation. They must not become hidden guard timers or action costs. |
| Artwork and screen size | Pixels belong to presentation/layout specifications. They do not determine logical movement or detection by themselves. |
| Gold and other rewards | Reference progression definitions. Do not invent a local payout, price, damage stat or extra currency to make an example look complete. |

A named-location sketch can describe a side-on room without committing to a tile grid or adding movement toward the camera. It is not proof of reachability. Validate the actual navigation and framing during blockout.

Every level records a **rules-profile reference**: the version or resolved specification of movement, turn ordering, detection, action ranges and reward eligibility that it uses. The [POC rules profile](poc-rules-profile.md) now supplies those provisional bindings for the first authored room. It is a small shared specification, not another runtime framework.

The POC portions of [Q02, Q03 and Q04](decisions-and-open-questions.md#open-choices-and-when-to-resolve-them) now have explicit provisional answers in that profile; final-game decisions still need testing. An author may verify an abstract solution under the named profile while clearly separating that evidence from Godot, device and player testing. If a level depends on an unresolved rule outside the profile, keep the dependency explicit and do not claim a legal walkthrough for it.

## Writing events and story beats

Describe each consequential rule using the same fields:

| Field | Required information |
| --- | --- |
| ID | Stable local name. |
| Trigger | The logical event being observed, such as a successful interaction or reaching an exit. |
| Conditions | Required entity states, encounter phase and other predicates. |
| Logical effects | Explicit state changes and the entities affected. |
| Scope and repetition | Attempt-local or campaign-related result; once per attempt, repeatable, or another defined eligibility rule. |
| Presentation | The visible/audible beat that explains the result, including cue references. |
| Reset and dependencies | Initial state on retry and any unresolved shared-rule dependency. |

Use explicit states such as `cold`/`warm` or `closed`/`open` instead of “the puzzle gets easier.” Reference the state change once and attach feedback to it. A footstep, finished animation, music transition or particle collision must not separately award gold or decide capture.

For competing triggers, refer to the globally chosen resolution order. A success and capture occurring in the same resolution cannot be settled by whichever animation happens to finish first. State whether repeated interactions do nothing, repeat a permitted effect or require another condition; do not leave the behavior implicit.

Story beats record their trigger, characters, intent, text or visual action, cue references and repetition policy. A timed beat may have a presentation duration; it does not silently advance puzzle time. Identify whether it temporarily blocks input, and keep that behavior separate from the logical turn rules.

## Reusable level template

Use this as the starting structure for individual documents at `docs/levels/<level_id>.md`. Replace placeholders with references or explicit open dependencies. Keep a proposed solution distinct from an abstractly verified or playtested solution. Runtime serialization is still part of the future content implementation.

```markdown
# <Level title>

## Identity and status
- Level ID:
- Kind: ordinary room / boss encounter
- Status: draft / ready for blockout / playtested / ready for production
- Design revision and tested build, if any:
- Region and story placement:
- Rules-profile references and unresolved dependencies:

## Purpose and entry
- Player-facing goal:
- Mechanic introduced, practiced or combined:
- Story purpose and continuity references:
- Entry conditions and required prior knowledge:
- Required equipment: none unless a shared design decision explicitly says otherwise

## Layout and entities
- Camera/framing reference:
- Logical locations, connections, starting position and exit:
- Actors: instance ID, type/behavior reference, role, position, initial state
- Mechanisms/props: instance ID, type, position, initial state, accepted actions
- Hazards, collectibles and optional-goal entities:
- What the player can see or infer before committing to an action:

## Outcomes and rewards
- Required objective predicates:
- Exit/completion predicate:
- Optional goals, explicitly excluded from required completion:
- Failure/capture conditions and shared resolution-policy reference:
- Reward references, ownership/source and eligibility-policy reference:
- Intended campaign/story results on successful completion:

## Rules and presentation
- For each rule: ID, trigger, conditions, logical effects, scope/repetition,
  presentation cues, reset state and dependencies
- Story beats: trigger, characters, intent/text/visual action, cues,
  input behavior and repetition policy
- Boss phases, if applicable: use the boss extension below

## Intended solution and alternatives
- Intended action sequence at the current level of precision:
- Valid alternatives, optional detours and expected dead ends:
- Unverified reachability/timing assumptions:

## Production and review
- Existing actor, mechanism, art, animation and sound references to reuse:
- New behavior or asset requests and their purpose:
- Retry, interruption and replay checks under the shared policies:
- Solvability, repeated-interaction and outcome-conflict checks:
- Phone-size readability and sound-off checks:
- Playtest observations, issues and next revision:
```

The outcome section must distinguish finishing an objective from completing the level. Opening a chest, stunning a guard or finishing a boss phase is not automatically a successful exit. Required and optional predicates must be explicit.

Reward references describe the intended result. Persistent commits and interrupted attempts follow [Saving and resuming](technical-architecture.md#saving-and-resuming); level authors do not add independent save points or direct file writes.

## Boss extension

A boss uses the same level template and shared abilities. Add a phase table; do not automatically add health points, damage, lethal attacks, a separate control scheme or a new real-time clock.

| Phase field | What to write |
| --- | --- |
| Entry condition | Which logical event enters this phase; which actor/prop states change. |
| Readable cue | How the player recognizes the phase and the next relevant threat or opportunity. |
| Challenge and response | The champion's behavior and the player actions/mechanisms that can answer it. |
| Transition predicate | The exact logical condition that ends this phase and its next state. |
| Failure/reset | The shared failure outcome and the state restored on retry. |
| Presentation and cost | Reused clips/cues plus any new animation, prop, behavior or camera request. |

There is no mandatory phase count. Prefer combinations of previously taught interactions, with clear signals and a nonlethal payoff. An apparent attack can be a net, blocked route or mechanical trap if its behavior is specified and within scope.

Phases are attempt-local state. Changing phase does not create a mid-boss checkpoint, grant a permanent reward or finish the level. The final phase should satisfy a clear completion prerequisite; the level's exit/completion transition then uses the shared reward and persistence path.

## Illustrative ordinary-room mapping

The earlier bakery mapping has been expanded into the canonical [Bakery Caper script](levels/level_bakery_01.md). Use that document as the worked ordinary-room example rather than maintaining a second abbreviated rule set here. Its supporting [profile](poc-rules-profile.md) specifies the shared guard response; “the guard is distracted” alone is not enough to implement a fair puzzle.

## Illustrative boss mapping

The following is a new example of the format, not a committed campaign encounter or a claim that its mechanisms already exist: a champion controls a workshop gate, and the dragon uses warmth and a wind-driven mechanism to clear a route without injury.

| Phase | Logical intent | Readable cue and response | Transition |
| --- | --- | --- | --- |
| Access the mechanism | Champion blocks access to a wind-driven gate control. A reachable oven can produce the same lure behavior introduced earlier. | The champion visibly notices the warm oven and leaves the blocking position under the chosen guard behavior. The player can then reach the control. | The player reaches the control's interaction location while access is valid. |
| Clear the route | The gate remains closed; the wind control can now be operated with gust. | The control and gate visibly connect. A gust activates the mechanism; the gate opens and a barrier keeps the champion on the other side without harming them. | Gate open and safe route available. The final exit is enabled, not automatically completed. |

Use explicit instance IDs for the champion, oven, control, gate, barrier and exit. Before blockout review, specify their complete initial state, repeated-use behavior, route graph and the champion's behavior after the lure. If the lure expires, the chosen rules must leave a reachable completion route or a clear retry outcome. Phase change alone must not trap the player in an unexplained unwinnable state.

The gate/control/barrier relationship is a mechanism request to evaluate for reuse and production cost. It is not free functionality implied by the word “boss.” The example needs shared-rule binding, reward ownership, asset references and an actual solution test before it is ready for production. It adds no automatic new protagonist ability or camera view.

## Authoring workflow and review

1. Draft the room's purpose and story placement, using the existing owners of mechanics and fiction.
2. Fill the template with stable entity IDs, states, objectives and a proposed solution. Record unresolved dependencies instead of inventing global rules locally.
3. Review reusable versus new behavior/assets. If a level needs a new mechanic or viewpoint, update the affected design and production estimate before expanding its art request.
4. Bind the logical layout and rules profile in a blockout. Trace a legal solution and meaningful alternatives; inspect reachability, clue visibility and repeated-use behavior.
5. Test early exit, optional goals, capture, conflicting outcomes, repeated triggers, retry, interruption and replay against the shared policies. An optional detour must not accidentally become a completion requirement.
6. Playtest the actual build, record observations and revise. Advance status only when its evidence exists; a filled template is not a passed puzzle test.

Use “ready for blockout” when the draft is concrete enough to test and its remaining assumptions are explicit. Use “playtested” only with a referenced build and observations. Use “ready for production” only after the required rules, legal solution, scope and applicable presentation checks are established. These are authoring workflow labels, not replacements for the project-wide [decision statuses](decisions-and-open-questions.md#status-definitions).

Future individual level scripts should use this playbook. Their runtime data format, loader and reusable behavior catalog will follow the prototype's needs under [Technical architecture](technical-architecture.md#content-and-reusable-scenes).
