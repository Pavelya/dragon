# Production plan

This document owns the sequence of work, milestone boundaries, scope estimates, and release preparation. It is a planning baseline, not a delivery commitment. The repository currently contains documentation and an educational animation schematic, not an implemented game or validated production-art pipeline.

Product intent is defined in [Vision and scope](vision-and-scope.md). Detailed visual acceptance criteria belong to [Art and animation](art-and-animation.md); gameplay rules to [Gameplay and progression](gameplay-and-progression.md); persistence and system design to [Technical architecture](technical-architecture.md). Milestone work must use those specifications rather than create competing versions here.

## Sequence and gates

| Phase | Deliverable | Evidence needed to continue |
| --- | --- | --- |
| 1. Camera and interaction blockout | A rough single-screen puzzle layout using placeholder shapes | Compare portrait and landscape at phone size; choose framing, readable character scale, and a workable touch interaction before production artwork. |
| 2. Minimal animation proof | One small in-engine Android scene with the first dragon rig | Pass the art document's single-scene criteria using the actual rendering pipeline. The second-room criterion belongs to phase 3. |
| 3. Reuse proof | A second room assembled from the same art and behavior kit | Pass the art document's reuse criterion, demonstrating a new layout and puzzle from the existing kit. |
| 4. Three-level POC | The bounded campaign opening specified below | Pass the POC criteria with reusable content, a visible ship milestone, local progress and integrated presentation on Android. |
| 5. POC evidence and scope review | Observed playtests and an updated production estimate | Decide whether to revise, reduce or extend the POC before adding content or polish. |
| 6. Optional polished vertical slice | Extend the validated POC to five representative levels | Demonstrate consistent quality and room-production cost, then review the evidence before committing to a campaign. |
| 7. Small complete campaign | A coherent beginning, progression, and family reunion ending | Balance and verify the whole journey, with scope based on evidence from the playable work. |
| 8. Release candidate | A tested Android package and complete store submission material | Recheck platform/account obligations and finish the applicable testing and submission process. |

These are successive gates. The three-room test discussed earlier is now the explicitly bounded POC below. The five-level polished slice is a possible later extension, not an additional requirement for completing the POC or a set of five extra levels.

## Minimal animation proof

Keep this first art investment to the [scope defined in Art and animation](art-and-animation.md#scope). That document owns the asset counts, actions, sequence duration and [single-scene acceptance criteria](art-and-animation.md#single-scene-pass-criteria). The [reuse criterion](art-and-animation.md#reuse-pass-criterion) is evaluated in the following phase.

The proof must use real imported assets and in-engine playback on Android. The existing [assembly schematic](../output/dragon-animation-anatomy.html) explains the method with placeholder shapes; it does not satisfy this gate or validate Android performance.

Revise the art, rig, timing, or framing while the investment is still small if the proof fails. A focused contribution from an animator on the first rig and clips is an option if that is the bottleneck. Generating a larger asset library is not a substitute for passing the proof.

## Three-level POC scope

**Status:** working scope defined on **2026-12-03**, pending implementation and playtesting. This section owns the POC's content limits and pass criteria. It does not declare the whole campaign complete or settle the global rules that are still open.

### Content envelope

| Grouping | POC target | Meaning |
| --- | --- | --- |
| Campaign | One campaign slice | The opening of the dragon's journey, ending with evidence of progress toward the ship. The full ship, space journey and family reunion remain later campaign content. |
| Region | One region | One coherent village/workshop setting built from a shared scenery kit. Produce the pieces needed by these rooms, not an entire future regional library. |
| Chapter | One chapter | One short narrative step, provisionally “First Coins”: establish the wish to go home, earn the first rewards and complete one ship milestone. |
| Levels | Three self-contained rooms | Teach, extend and combine the same small interaction vocabulary. The final room includes a restrained champion encounter. |

Campaign, chapter and region identify context; they do not each require a selection screen, map, progression subsystem or separate runtime controller. In this POC the chapter takes place in the region. That is not a permanent rule that every chapter must fit inside one region or that every region must contain only one chapter. The [playbook vocabulary](level-authoring-playbook.md#shared-vocabulary) defines these terms for authoring.

### Level roles

These are scope assignments and working labels. Bakery Caper now has its [first complete authoring script](levels/level_bakery_01.md), with abstract specification checks but no playable build. The other room specifications are still future work under the [Level-authoring playbook](level-authoring-playbook.md).

| Level | Role | What it must establish | Reuse boundary |
| --- | --- | --- | --- |
| 1. Bakery caper | Teach | Movement, warm breath, direct interaction and a readable reward/exit; the [existing story premise](story-and-world.md#opening-caper-example) supplies the fiction. | Introduce the core dragon, guard and first mechanisms with the simplest presentation needed. |
| 2. Workshop route | Extend | Introduce gust and a different decision using a wind-driven mechanism, then connect it to the same reward/progress loop. | Reuse the character, guard archetype, camera and environment kit; no new protagonist ability or visual region. |
| 3. Champion's gate | Combine | A small boss-style puzzle combines the already introduced interactions with visible encounter phases and a nonlethal route to the exit. | Reuse the guard archetype as a champion role, plus the existing mechanisms. No separate combat model, new boss arena, new camera view or bespoke full character rig. |

The playbook's boss example is format guidance, not an approved layout. For this POC, the final room must use mechanisms established in the earlier rooms; revise the example if its barrier, trap or other proposed behavior would introduce another system. Phase changes remain part of the unfinished attempt under the shared persistence policy.

### Included production work

- One playable dragon rig and one reusable guard archetype, with only the actions and states the three rooms require. A champion label or simple presentation variation is sufficient; it does not require another enemy type.
- Minimal helper/story framing, using a short visual exchange, text or a still/portrait where sufficient. Do not build an additional fully animated companion system for the POC.
- A single shared setting, fixed side-on gameplay view, and one selected orientation after the existing blockout comparison. Keep critical puzzle information in view.
- Warm breath, gust and direct interaction, supported by the movement, detection and failure rules selected for this prototype.
- A simple ship-progress/camp view and one recognizable construction milestone. The chapter resolves its small objective while the journey home remains unfinished.
- Minimal navigation and feedback sufficient to start, continue, retry and replay the POC rooms. No full campaign map or campaign/chapter selection system is needed.
- Enough offline music, sound and controls to assess the scene; follow [Audio](audio.md) without producing its entire future soundtrack set first.
- Local progression and interruption handling following [Technical architecture](technical-architecture.md#saving-and-resuming).

Food, equipment progression, shops, crafting/material inventories, paid gold, purchases, ads and elaborate cinematics are deferred from the POC. Their consideration elsewhere in the game design does not make them dependencies of these three rooms. A complete ship, launch sequence and family-reunion ending are also outside this opening slice.

### Rule decisions required for the POC

The [POC rules profile](poc-rules-profile.md) now supplies explicit provisional answers for the relevant parts of [Q02, Q03 and Q04](decisions-and-open-questions.md#open-choices-and-when-to-resolve-them): movement/action costs and resolution order, guard detection/capture/retry, and reward eligibility and milestone budget. Test that profile in the blockout and record revisions; its values do not establish the final campaign economy.

Record temporary choices as a versioned prototype rules profile when they are tested. Do not leave them to differ silently between the three room scripts. Also select the orientation, build environment and reference Android phone before judging visual quality or device performance.

### POC pass criteria

The POC is complete when the three rooms can be played as a connected Android build and provide the following evidence:

- The first room teaches the necessary actions and story goal without repeated explanation; later rooms create different decisions with those actions. Record actual playtest observations rather than assume that three finished layouts prove enjoyment.
- The single-scene and reuse checks in [Art and animation](art-and-animation.md#visual-proof-and-acceptance-gate) pass. Later rooms reuse the rig, behaviors and kit rather than replace them with unrelated art or one-off code.
- The player sees eligible rewards become saved progress and reach the chapter's ship milestone. Replaying, retrying or reopening a completion screen does not accidentally duplicate a completion reward.
- The applicable save/lifecycle checks in [Technical architecture](technical-architecture.md#verification-when-implemented) pass, including interruption during the champion encounter. Its phase state is not a new disk checkpoint.
- The integrated scene is understandable with sound off and meets the relevant [audio acceptance checks](audio.md#audio-acceptance) with sound on.
- The three room specifications use the playbook, reference the selected rules profile, and have a verified legal solution in the tested build. New content requests and unresolved issues are recorded for the next scope review.

After evaluation, decide whether to refine this POC, extend it into the polished slice below, or change the approach. Passing it establishes a feasible small game loop and production method, not market demand or release readiness.

## Optional five-level vertical slice

Author the room specifications with the [Level-authoring playbook](level-authoring-playbook.md). Track each script's rules dependencies, reused/new content and validation status before treating it as production-ready. Use the same template with its phase extension for any later boss encounter.

If the POC evidence supports expansion, extend the same slice to the following working target. The five levels include the POC rooms; they are not five additional levels. This stage targets more representative polish and production consistency and is not required to call the three-level POC complete.

The working target is:

- Five short levels in one visual region, including an approachable introduction and later combinations of the same rules.
- One guard type and three selected reusable interactions.
- One companion and one antagonist presentation, using restrained story delivery.
- One visible ship-construction milestone.
- The save/resume behavior specified in the technical architecture.
- Enough music and sound to assess the intended presentation, with readable play when muted.

The slice should exercise normal success, failure/retry, level replay, returning to the hub, and interruption of a mobile session. It should reveal whether the systems work together rather than merely demonstrate separate features. Revisit the POC's provisional reward and guard rules through the canonical profile, gameplay specification and decision register when that evidence warrants a change.

## Playtest questions

An initial qualitative test with approximately five to ten relevant players can help expose problems. This is a suggested research group, not a statistical validation sample or a Google Play requirement.

Observe whether players understand movement and interaction without repeated explanation, recognize the next goal, understand how treasure helps the dragon get home, and show interest in another room. Watch for mis-taps, unreadable clues, tedious waits between turns, and puzzles that feel repeated. Record behavior and short feedback alongside the build version; avoid treating invented numerical thresholds as evidence of market demand.

Make a decision after the test: continue the baseline, revise a specific part, or reduce scope. An attractive illustration alone does not answer these questions, and existing comparable games do not establish likely sales for this one.

## Provisional first-release scope

The discussed planning envelope is **20–30 short authored levels across three visual regions**, roughly three to four hazard or enemy behaviors, a small amount of equipment progression, and one complete ending. These are estimates for scope planning, not approved content counts.

Choose final counts after the slice establishes the cost of making a good room. Campaign rewards must make the intended ending reachable through normal play. Determine the value and purpose of optional treasure and replaying before producing every level. The detailed economy belongs to the gameplay document.

Keep the complete family-reunion arc even if the campaign becomes smaller. Optional cosmetics, extra equipment, additional regions, or extra character behaviors are candidates for deferral when they threaten the core experience. Avoid adding open-world exploration, multiplayer, player-created dungeons, live events, farming systems, or a full shop simulation to this release.

## Commercial model

A free introductory chapter with a single full-game unlock was proposed as a fit for a finite story. It is **not a confirmed monetization decision**. Pricing, chapter length, billing integration, and the final business model remain open.

Leave ads, purchases, and monetization SDKs out of the mechanics and animation proofs. The baseline does not use purchasable gold to balance the ship journey. Any commercial integration should follow evidence from the playable slice and the applicable store requirements at that time.

## Android release preparation

Use the dated platform facts in [Research and sources](research-and-sources.md#android-publishing-facts) as a starting reference, then recheck them before submission. Account ownership alone does not prove that the account already has production access.

Release work includes producing the appropriate signed package, checking the engine and any native dependencies against current compatibility requirements, testing supported hardware and screen shapes, verifying persistence and interruptions, and preparing store images and descriptions that match the actual game. Confirm the applicable audience, content-rating, privacy/data disclosures, account checks, and testing workflow in Play Console.

The platform's conditional closed-test requirement is distinct from the qualitative playtest above. Where it applies, completing the test is followed by an application for production access; the plan must allow for review and any further action requested by the platform.

## Effort estimates and major risks

The earlier working estimates were **one to three focused weeks for a mechanics prototype** and **roughly four to eight full-time months for a modest polished release**. They assume a developer comfortable with programming and can be longer while learning the engine, animation, or Android release workflow, or while working part time. They are planning judgments, not researched guarantees or deadlines.

The main uncertainties are character-art consistency, animation authoring and cleanup, puzzle quality, touch readability, and real-device testing. AI can assist these tasks but does not eliminate them. Update the estimate after the reuse proof and POC, and again if the polished slice is pursued, using the observed work required per asset and per room. The earlier mechanics-prototype estimate is not a separate delivery promise for the integrated POC.

The immediate next milestone is the camera/interaction blockout, followed by the minimal animation and reuse proofs on the way to the bounded POC. Production asset generation begins only at the scale needed for those gates.
