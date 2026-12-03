# Technical architecture

**Status:** proposed implementation architecture for the documented baseline. No Godot project or runtime code exists yet. The player-facing save policy below reflects the accepted discussion; service names, data boundaries and storage hardening are proposed implementation choices.

This document owns runtime structure, state flow, persistence and Android interruption behavior. Gameplay rules belong to [Gameplay and progression](gameplay-and-progression.md), visual composition to [Art and animation](art-and-animation.md), and tool/version selection to [Tools and workflow](tools-and-workflow.md).

## Runtime shape

Build a small offline Godot application. There is one local campaign, one currently active room, and a presentation layer for that room. There is no server, player account, multiplayer synchronization, cloud-save service or runtime generative-AI dependency in the baseline.

The application should remain understandable to one developer. Use ordinary scenes, resources and small scripts; a general-purpose framework, elaborate dependency injection system or entity-component architecture is not required for this scope.

## Responsibilities

Names below describe logical modules, not existing classes or an obligation to make each one an autoload singleton.

| Responsibility | Owns | Does not own |
| --- | --- | --- |
| Application/session controller | Boot, room/hub/menu transitions, pause and resume | Puzzle rule outcomes |
| Campaign progress | Completed levels, banked rewards, ship/equipment/story progress | A dragon's current room coordinates or pose |
| Level definition | Stable content IDs, initial layout, actor/prop setup, goals, guard patterns and relevant story hooks | The player's changing attempt state |
| Room state and rules | Current positions, prop states, hazards, attempt collectibles, action validation and outcomes | Sprite transforms, particles or file writes |
| Room presentation | Character/prop animation, visual feedback, camera/layers, sound-event playback | Deciding whether an action earned gold or a guard captured the dragon |
| Input/UI | Converts taps into intended actions; displays available actions and progress | Direct mutation of campaign rewards |
| Save service | Reads, validates, versions and writes campaign progress/settings | Level balancing or the meaning of replay rewards |

Use stable IDs for levels, rewards, ship milestones, equipment and story flags. Persistent data should not depend on a node's editor display name or a scene-tree path that may change during art iteration.

## Turn and presentation flow

The turn-based model is a working gameplay proposal. The [POC rules profile](poc-rules-profile.md#resolution-order) supplies provisional exact action costs, response order and capture priority for the POC; final-game validation remains tracked in the [decision register](decisions-and-open-questions.md#open-choices-and-when-to-resolve-them).

The proposed runtime boundary is:

```mermaid
flowchart LR
    Input[Tap intent] --> Validate[Validate action]
    Validate -->|valid| Resolve[Resolve room rules]
    Resolve --> State[Update room state]
    State --> Present[Animate and play cues]
    Present --> Plan[Accept next action]
    Validate -->|invalid| Plan
```

Resolve a valid action once, then present its result. Prevent a second submission from resolving the same action while its presentation is underway. An idle animation can continue while the player considers a move; it must not cause another guard turn.

Animation controls appearance and timing, while rules determine logical positions and outcomes. A squash, moving tail or dust effect should not accidentally move the dragon to a different puzzle location. Mouth, equipment and effect anchors belong to the character scene rather than being manually placed in every level.

A lightweight session state machine can distinguish boot/loading, menu/hub, room planning, action resolution/presentation, completion, retry and pause. Exact scene boundaries can be simplified during the first prototype. They must preserve the separation between a successful persistent completion and an unfinished room attempt.

## Content and reusable scenes

The [Level-authoring playbook](level-authoring-playbook.md) defines the human-readable level specification, entity vocabulary and boss extension. Translate validated specifications into authored content and shared behaviors; its example notation is not an implemented schema or a requirement for a new scripting-language runtime.

Author levels from reusable character, mechanism and regional scenery scenes. The same guard behavior or chest interaction should not be copied into separate scripts for each room.

A level definition needs enough data to establish its initial state, available interactions, objective and exit. The POC profile selects explicit named-anchor connections for its first blockouts. Runtime serialization and any later replacement of that representation remain design decisions; a revised representation must preserve or deliberately revise the dependent rule profiles and level traces.

Keep visual dressing separate from gameplay-critical placement. A backdrop variation should not change walkability. Collision, interaction areas and any light occluders should be authored deliberately rather than inferred from the transparent borders of generated artwork.

### Proposed future repository layout

This layout is a working recommendation. These game directories have **not** been created by documenting it.

```text
README.md
docs/                        Design, decisions, production and research
output/                      Existing explanatory material
game/
  project.godot              Future Godot project root
  scenes/                   App, rooms, characters, props and interface
  scripts/                  App flow, room rules and persistence
  content/                  Campaign and authored level resources
  assets/                   Runtime character, environment, FX, UI and audio assets
art/                        Editable source artwork and audio projects
```

Keeping `game/` as the future engine root leaves documentation, explanatory fragments and editable masters outside routine Godot asset import. The asset manifest/provenance convention is owned by [Tools and workflow](tools-and-workflow.md). Decide large-file handling when real source assets exist; no Git LFS or new asset service is assumed.

## Saving and resuming

This section is the authoritative save behavior. "Local save" means campaign progress stored on the phone, without requiring internet access or an account.

### Player-facing behavior

| Event | Required behavior |
| --- | --- |
| Enter a room | Record its stable ID as durable resume/navigation metadata. This writes no intermediate puzzle state and banks no attempt rewards. |
| Complete a level | Bank that successful attempt's eligible rewards and save campaign changes automatically. |
| Construct a ship part or change persistent equipment/progression | Save the resulting persistent change immediately; automatic changes caused by completion can be part of the same completion write. |
| Collect gold during an unfinished room | Keep it in the current attempt. It becomes permanent only on successful completion. |
| Retry, fail or relaunch during an unfinished room | Start that room again from its initial state; keep previously saved campaign progress. |
| Briefly switch to another app while the game process survives | Pause the current room and continue that in-memory attempt when the player returns. |
| Android terminates the suspended process | On the next launch, load campaign progress and restart the unfinished room. There is no disk checkpoint of its intermediate state. |

The baseline has no manual save button, multiple manual save slots or checkpoints inside short rooms. Remembering the room selected at entry supports the restart policy; it is not an in-room progress save. A settings change should also be persisted when made. The exact application Back-button/menu interaction remains an implementation/UI choice; leaving an attempt must not erase banked progress.

Local storage does not provide a cross-device or reinstall-recovery promise. Cloud/backup features are outside this baseline.

### Persistent data boundary

The save format should carry a format version and the campaign facts needed to restore progress. Conceptual fields include completed level IDs, claimed reward keys, banked gold, ship milestones, equipment unlocks, story flags, resume/navigation metadata and settings. Settings include the music/effects preferences specified in [Audio](audio.md#playback-and-player-controls). The exact serialized schema is not implemented or finalized.

Do not serialize the entire active scene tree, current guard positions, half-completed mechanisms, transient particles or the dragon's pose. Persist the entered room's stable ID so a cold launch can restart that particular unfinished room, including a replayed room. Clear or advance that resume marker as part of successful completion. It restores navigation to the room's initial state, never its interrupted state.

Gold use is owned by [Gameplay and progression](gameplay-and-progression.md), with provisional POC values and eligibility in the [rules profile](poc-rules-profile.md#rewards-and-chapter-milestone). Preventing a duplicate completion submission is distinct from a replay reward policy. The POC now explicitly selects first-clear-only payouts; that choice does not settle the broader game's future economy.

### Completion transaction

Treat the level result, its banked reward, any resulting unlocks, ship/story changes and resume-marker update as one logical progress transaction. The UI must not independently award the reward a second time when an animation ends or a completion screen reopens.

Give a completion operation an identity or equivalent guard so retrying the same commit cannot duplicate rewards. The concrete strategy must be designed with the final replay policy. If persistence fails, retain the result in memory and provide a clear retry/recovery path rather than silently claiming that it is safely stored.

Serialize campaign, navigation and settings writes through one save owner. A stale navigation/settings snapshot must not overwrite a newer completion. While a completion is pending or awaiting a failed-write retry, preserve its result and block destructive room restart/abandon navigation; background pause must not start a competing resume-marker update. Once the write succeeds, release the normal completion navigation. This is a proposed runtime guarantee to verify on device, not something the abstract specification model tests.

### Storage and reliability proposal

Use Godot's writable `user://` data location for saves/settings, not bundled `res://` game content. A small versioned, human-readable format is a reasonable starting point; choose the final representation when the schema is defined. The official references are catalogued in [Research and sources](research-and-sources.md).

Write through a temporary file in the save location, validate it, retain a last-known-good backup and replace the active save using behavior verified on Android. A damaged or incompatible file should not silently overwrite the backup. Define recovery messaging and migrations before calling persistence release-ready.

Do not depend on a quit callback as the main save boundary. Android can terminate a suspended application without a final opportunity to write. Save at the meaningful boundaries above, and use lifecycle pause/resume handling for transient input, animation and audio. Resume an in-memory presentation without resolving the action again or replaying already-fired cues; the player-facing audio requirements are owned by [Audio](audio.md#playback-and-player-controls).

## Android integration boundaries

The exported build must be tested on real reference phones early. Tool/export versions, target API, packaging, native-library requirements and conditional Play account testing rules are external facts owned by [Research and sources](research-and-sources.md), not fixed forever by this architecture.

Target API and minimum supported Android version are different decisions. The latter, supported screen range and reference hardware remain open. Layout/scaling behavior belongs to [Art and animation](art-and-animation.md).

If the proposed one-time purchase model is later chosen, its store integration needs a separate design. An in-game purchase screen, entitlement schema, ads SDK or network service is not already implied by this offline prototype architecture.

## Verification when implemented

Use focused checks at the boundaries that can lose progress or alter puzzle behavior: action resolution, reward commit/retry, save loading/versioning and lifecycle interruption. In particular, verify completion once, repeated submission of that completion, relaunch after a save, unfinished-room restart, suspended-room resume and save-write failure.

These are future runtime implementation checks, not tests claimed to exist. The independent [Bakery specification model](../tools/verify_bakery_spec.py) checks only a manual abstract rule/reward model; it does not exercise Godot, actual file writes or Android lifecycle. The production milestones are owned by [Production plan](production-plan.md); the detailed visual acceptance checklist is owned by [Art and animation](art-and-animation.md).
