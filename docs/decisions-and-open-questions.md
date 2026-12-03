# Decisions and open questions

This register records the discussion through **2026-12-03**. It owns decision status; linked subject documents own the actual specification. No game implementation or art-quality proof has been completed.

## Status definitions

| Status | Meaning |
| --- | --- |
| Confirmed | The user explicitly selected the direction or accepted the behavior in the discussion. |
| Working baseline | A coherent recommendation documented for the first prototype. It is not yet a validated result or a separately approved final specification. |
| Open | A choice or tuning problem still needs an answer. The current docs intentionally do not invent that answer. |
| Parked | An explored alternative or extension outside the selected starting scope. |

Within a subject document, baseline language describes what a prototype should try. It must not be read as a claim that the behavior already exists. New implementation details proposed in these documents inherit working-baseline status unless a confirmed decision already determines them.

## Confirmed direction

| ID | Decision | Owning document |
| --- | --- | --- |
| C01 | Use The Smallest Hoard as the working title and pursue the treasure-puzzle adventure direction. | [Vision](vision-and-scope.md) |
| C02 | The protagonist is a good baby dragon that hatches from an egg on Earth and seeks gold for a ship home to its family on the dragon planet. | [Story](story-and-world.md) |
| C03 | Target Android, with one developer and AI assistance as the production context. | [Vision](vision-and-scope.md) |
| C04 | Use levels rather than an open world; keep conflict gentle and explore fairy-tale role reversals. | [Gameplay](gameplay-and-progression.md) and [Story](story-and-world.md) |
| C05 | Use offline local progress with automatic saves on completed levels and subsequent ship/equipment changes; short-room interruption behavior follows the accepted save explanation. | [Saving and resuming](technical-architecture.md#saving-and-resuming) |

## Working baseline

| ID | Proposal to carry into pre-production | Owning document |
| --- | --- | --- |
| B01 | Compact, turn-based puzzle rooms with tap movement and contextual object interaction. A versioned profile now supplies precise provisional POC costs and resolution order; final-game validation remains open. | [Gameplay](gameplay-and-progression.md), [POC profile](poc-rules-profile.md) |
| B02 | Fixed side-on dollhouse composition. Portrait is a starting hypothesis; compare it with landscape before production art. | [Art and animation](art-and-animation.md) |
| B03 | Gold advances the ship; equipment unlocks through milestones or rescued helpers and food is optional outside the POC. Found materials remain a possible later mechanism. POC rewards have provisional profile values; final campaign tuning remains open. | [Gameplay](gameplay-and-progression.md), [POC profile](poc-rules-profile.md#rewards-and-chapter-milestone) |
| B04 | A fairy-tale Earth, family message in the shell, goblin inventor, starfire-conducting gold, a self-serving heroic prince and sympathetic supposed monsters form one coherent story baseline. | [Story](story-and-world.md) |
| B05 | Godot with GDScript and restrained 2D rendering; no runtime AI or online service. Exact versions and dependencies must be pinned for the prototype. | [Tools](tools-and-workflow.md) and [Architecture](technical-architecture.md) |
| B06 | A hybrid character rig with prepared cutout art, selected replacement drawings and separate effects; validate a small Android scene before generating a library. | [Art and animation](art-and-animation.md) |
| B07 | A recurring family motif, a small instrumental soundtrack and synchronized sound cues; visual feedback remains sufficient with sound off. | [Audio](audio.md) |
| B08 | Staged blockout and animation/reuse proofs lead to a bounded POC, a possible later polished slice and a modest authored release. All counts and time ranges are planning targets. | [Production](production-plan.md) |
| B09 | Explore a free opening chapter/demo with a one-time full-game purchase or unlock. Pricing and final monetization are undecided. | [Production](production-plan.md) |
| B10 | Separate game rules, presentation and campaign persistence in a small offline runtime; persistence hardening and the future folder layout are proposed architecture. | [Architecture](technical-architecture.md) |
| B11 | Use a shared authoring vocabulary and human-readable level template, with a boss-phase extension. Validate the format through actual level drafts; it does not finalize global rules or introduce an executable scripting language. | [Level-authoring playbook](level-authoring-playbook.md) |
| B12 | Use the bounded POC scope, content limits and pass criteria in the production plan before deciding whether to extend into the optional polished slice. The POC is an opening campaign slice, not the complete journey home. | [POC scope](production-plan.md#three-level-poc-scope) |
| B13 | Use `poc-rules-0.1` for the first complete level script and its abstract verification. It provisionally binds navigation, turns, lure/capture and reward eligibility for blockout; it does not constitute a validated final game design. | [POC profile](poc-rules-profile.md), [Bakery Caper](levels/level_bakery_01.md) |

## Open choices and when to resolve them

| ID | Question | Resolve before | Owner |
| --- | --- | --- | --- |
| Q01 | Does portrait keep the full puzzle and dragon readable, or is landscape better? What is the safe play area across screen shapes? | Production character and environment scale is fixed | [Art](art-and-animation.md) |
| Q02 | Validate the named-anchor movement, action costs, Wait and resolution order provisionally defined in `poc-rules-0.1`; decide whether to retain or revise them for the final game. | First mechanics prototype is evaluated as a repeatable puzzle | [Gameplay](gameplay-and-progression.md), [POC profile](poc-rules-profile.md) |
| Q03 | Validate the POC profile's detection/capture/retry behavior. Optional protection, undo and challenge goals remain outside that resolved POC subset. | Polished gameplay slice | [Gameplay](gameplay-and-progression.md), [POC profile](poc-rules-profile.md) |
| Q04 | Validate the POC profile's first-clear/replay policy and small ship budget; define final campaign rewards and any richer replay/scoring system later. | Persistent reward accounting and campaign balance are finalized | [Gameplay](gameplay-and-progression.md), [POC profile](poc-rules-profile.md#rewards-and-chapter-milestone) |
| Q05 | How many ship milestones and story beats are needed for the eventual campaign? What are the final character names, dialogue, setting details and opening sequence? | Campaign scripting and final story artwork | [Story](story-and-world.md) |
| Q06 | What is the approved dragon design and pose range? Which actions actually need mesh deformation or replacement drawings? Does native Godot authoring suffice? | Asset-library expansion | [Art](art-and-animation.md) |
| Q07 | Which Godot release/export templates, SDK packages and any native dependencies will be pinned? What minimum Android version and reference devices define support? | Reproducible Android prototype and release planning | [Tools](tools-and-workflow.md) |
| Q08 | Which audience, difficulty range and accessibility settings are needed? What frame pacing, memory and battery behavior are acceptable on the reference phone? | Polished slice and store declarations | [Vision](vision-and-scope.md), [Gameplay](gameplay-and-progression.md), [Production](production-plan.md) |
| Q09 | What exact save schema, recovery behavior and migration policy will ship? How does the UI handle an unsuccessful progress write? | Persistence is considered release-ready | [Architecture](technical-architecture.md) |
| Q10 | Is the one-time purchase model appropriate, what is its price, and how much content belongs in the free portion? | Store integration and final release scope | [Production](production-plan.md) |
| Q11 | Is the working title available for the intended store listing, and does the intended audience respond to this particular game? | Public branding and a release commitment | [Research](research-and-sources.md) and [Production](production-plan.md) |
| Q12 | What content can actually be completed within the developer's available time, and is focused art/animation help needed? | Expansion beyond the validated slice | [Production](production-plan.md) |
| Q13 | How should validated level briefs map to versioned content resources and shared actor/mechanism definitions? | Implementing the first reusable level-content loading path | [Architecture](technical-architecture.md), [Level-authoring playbook](level-authoring-playbook.md) |

## Parked alternatives

The arcade-escape and cozy-job directions remain research context, not parallel game modes to implement. Their summaries and lessons are preserved in [Research and sources](research-and-sources.md). Optional smoke distraction, extra movement abilities, richer lighting and specialized animation tooling require a demonstrated need before entering the starting scope.

## Change control

When a decision changes:

1. Edit the owning specification.
2. Update the status or open question here and record the reason or prototype evidence.
3. Update affected links, dependent assumptions and milestone gates.
4. Remove or clearly retire the superseded rule. Do not retain contradictory active versions in separate documents.

Keep external policies and licensing facts in [Research and sources](research-and-sources.md), with a verification date. A policy update does not automatically change game design; a validated prototype does not automatically settle purchase or audience questions.
