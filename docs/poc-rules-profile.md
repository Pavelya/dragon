# POC rules profile

**Profile ID:** `poc-rules-0.1`  
**Status:** provisional specification for blockout, authored **2026-12-03**. It supplies concrete choices needed to script the POC; no Godot implementation or player validation is implied. Final-game rules and balance remain open.

This document owns the POC's shared action costs, resolution order, basic guard response and reward tuning. [Gameplay and progression](gameplay-and-progression.md) owns the broader design intent; [Technical architecture](technical-architecture.md) owns persistence. Individual [level scripts](levels/level_bakery_01.md) own layouts, dialogue, local states and bindings to these rules.

## Content bindings

| Field | POC binding |
| --- | --- |
| Campaign context | `campaign_main`; an opening slice, not the whole journey |
| Region | `region_village_workshops` |
| Chapter | `chapter_first_coins`; display title “First Coins” |
| Order | `level_bakery_01` → `level_workshop_02` → `level_gate_03` |

The latter two level IDs reserve references for future scripts; those scripts and their runtime resources do not yet exist. Chapter/region labels do not imply additional selection screens or controllers. The content envelope remains in [Production plan](production-plan.md#three-level-poc-scope).

## Positions, actions and input

Use an explicit graph of named player anchors. An edge is one traversable connection, not a meter, pixel distance or tile. A level must draw every player edge as visible side-on travel. There is no automatic routing across several edges.

| Intent | Validity and result | Turn cost |
| --- | --- | --- |
| Move | Tap an anchor directly connected to the current anchor; traverse that one edge. | 1 |
| Warm breath | Enable the ability in the level, stand at the target's authored interaction anchor, then activate its contextual action. | 1 |
| Gust | Same targeting/cost convention when a later level introduces it; the mechanism's effect belongs to that script. It is unavailable in Bakery Caper. | 1 |
| Direct interaction | Meet the authored position/state requirements, then activate the contextual action. | 1 |
| Wait | Explicit Wait control advances one action without moving. It is optional in the solution, not a wall-clock timer. | 1 |
| Inspect/select | Select a prop, inspect its state, read a tooltip or select a disabled action. | 0 |
| Invalid action | Nonadjacent movement, unavailable ability, out-of-range action or unmet interaction predicate: show why; change no room state. | 0 |
| Presentation/system action | Read/skip a beat, open settings/pause, adjust audio or resume the app. | 0 |

Tapping a prop opens a small contextual action prompt. Its action button commits the turn only if valid. Out-of-range prompts show the needed anchor and a disabled action; they do not secretly move the dragon. Tapping the current floor anchor is a zero-cost no-op. Tapping a nonadjacent anchor gives “Move one footprint at a time.”

Mark adjacent move targets, interactive objects and watched areas visibly. Accept one turn submission at a time; ignore additional world-action taps while the resulting presentation plays, rather than queueing unexpected movement. The player can think indefinitely without advancing the room.

## Resolution order

For each submitted action:

1. Validate against the current logical state. Reject invalid actions without incrementing the turn or changing a timer.
2. Increment the turn index and apply the valid player action to the room's working state. A return action creates a completion candidate; it does not write progress itself.
3. Apply mechanism responses and guard-lure activations/refreshes caused by that action.
4. Update guard counters. A guard activated/refreshed on this action keeps its full new counter. Otherwise decrement a positive lure counter by one; zero restores its posted state.
5. Evaluate capture against the resulting player position and guard state. Capture wins over a completion candidate; discard that candidate and any pending completion-only effects if captured.
6. If not captured and the authored completion predicate holds, hand the result to the architecture's completion transaction. Otherwise remain in planning after presentation.
7. Present the ordered logical events exactly once. Clip lengths and cue callbacks cannot rerun rule resolution or bank a reward.

Movement has no intermediate logical checkpoints within one edge. Capture is evaluated at the destination after the guard update; pixel-level contact during animation is not another detection system. A level must not draw an edge through an obstacle that contradicts its legal traversal.

For future rooms with several responding entities, process them in explicit authored order and perform the capture check after all responses. Bakery Caper has one guard. State that would require conflicting writes to the same object is an authoring error to resolve before blockout, not something animation timing arbitrates.

## Reusable guard response

`guard_posted_lured` is a requested reusable behavior, not an existing class. Each room binds a posted NPC anchor, an oven/lure NPC anchor, the watched player-anchor set and the relevant lure mechanism.

| State | Behavior |
| --- | --- |
| Posted | Occupy the posted NPC anchor and capture a dragon whose resolved player anchor is in the watched set. |
| Lured | Occupy the lure NPC anchor, visibly attend to the lure, and ignore the dragon for detection while the counter is positive. |

The POC lure window is **8 subsequent valid player actions**. The successful warming action starts or refreshes the counter to 8 and does not decrement it. Subsequent valid moves, Wait and interactions consume it. A refresh replaces the counter with 8; it never stacks, consumes gold or grants a reward. Bread/heat is cosmetic machinery state, not a food inventory or consumable resource.

At zero the guard returns to its posted anchor before capture is tested. Leaving a watched anchor for a safe anchor on that action is safe; arriving at or remaining on a watched anchor is captured. NPC movement between its two anchors is presented laterally using the same side-view rig and does not add a player depth-movement axis.

Use a numeric “actions remaining” indication and a visible watched-zone boundary, with shape/text as well as color. At one remaining action, show “Guard returns after your next action.” Inspection, dialogue, animation and pause never consume the counter. This is a deterministic introductory rule, not a promise that all future guards must be distracted by bread.

## Failure, retry and tutorial state

Capture ends the attempt without injury, damage points, lives or a permanent penalty. Stop accepting world actions and offer Retry or return to camp. Retry rebuilds the room's complete initial state; restarting a boss would also reset its phases. The persistence behavior is defined once in [Saving and resuming](technical-architecture.md#saving-and-resuming).

These restart/abandon choices apply to an active or captured attempt, not a pending successful completion. While its save commit is in flight or awaiting retry, retain the result and disable destructive room navigation until the write succeeds. System pause does not cancel the transaction or create a separate navigation save; the architecture owns serialization of progress writes.

Tutorial and story prompts do not advance turns. Keep their per-attempt/session repetition markers out of the active-room save. On Retry in the same process, suppress the long briefing but restore all puzzle state. A cold restart of an unfinished first clear may replay its skippable briefing. Completed-level records can suppress that briefing on a later replay without adding a mid-room checkpoint.

No undo, star rating, optional collectible score or equipment protection is required by this profile. A level may have an explicit optional goal only after specifying its scope and reward policy. Bakery Caper has none.

## Rewards and chapter milestone

The following values are **POC tuning**, not the final campaign economy:

| Successful level | Stable reward key | First eligible clear | Later clears |
| --- | --- | --- | --- |
| `level_bakery_01` | `level_bakery_01.main_reward` | 10 gold | 0 gold |
| `level_workshop_02` | `level_workshop_02.main_reward` | 10 gold | 0 gold |
| `level_gate_03` | `level_gate_03.main_reward` | 10 gold | 0 gold |

Only a successful completion can claim its key. A failed, abandoned or unfinished attempt pays nothing. Returning an owned quest object can establish eligibility; the object's contents are not automatically the dragon's gold. Bakery Caper's separate payment is a voluntary reward from its owner.

For this POC, banked gold means cumulative gold committed to the ship. It is not a spendable shop wallet. Completing the three first clears yields **30 committed gold** and constructs one **seat module**, `ship_seat`, automatically. Require all three level completions and that total for the chapter milestone. The first two results show partial funding; neither constructs another ship component. Do not subtract the total when the seat appears or count the same gold twice.

Claimed reward keys, completed levels, newly unlocked content, gold and any milestone changes are committed together through the architecture's save service. The claimed-key set makes repeating the same completion or replaying an already completed level ineligible for another payout. A changed tuning value does not retroactively grant a previously claimed key a second reward.

After the first Bakery Caper clear, unlock `level_workshop_02`, leave the next room selectable, and show camp progress. No unfinished second room is loaded merely to remember that unlock. On successful room completion clear the active resume marker; on entering a room set its marker as defined by architecture.

On a replay, identify the reward as already collected and use a repeat-thanks presentation without another coin transfer. First-clear story flags are monotonic: they are not erased by retrying a later level.

## Versioning and evidence

Level scripts reference `poc-rules-0.1` explicitly. Change the profile ID and recheck all dependent traces if action costs, timer order, capture, reward eligibility or bindings change. Do not mix profile versions in one POC build without an explicit migration/test plan.

This profile provisionally answers the POC portions of Q02, Q03 and Q04 in the [decision register](decisions-and-open-questions.md). It does not settle orientation, final difficulty, final campaign balance, engine serialization or release-ready save recovery. Any abstract solver checks establish properties of this specification only; visual, Godot, Android and player testing remain separate evidence.
