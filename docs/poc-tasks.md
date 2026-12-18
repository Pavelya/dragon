# First Coins · POC task tracker

**Goal** — Play Bakery Caper, Workshop Route and Champion’s Gate in one offline Android build. Earn the first ship component, see it installed at camp and replay the rooms. The journey home continues beyond this chapter.

## How to use this list

| Say this to the agent | What happens |
| --- | --- |
| **Work on task T01** | The agent reads the repo, does the work, tests it and updates this page. |
| **Work on the next task** | Resume available work or start the first task whose prerequisites are complete. |
| **What do you need from me?** | Summarize the open human checks and the instructions in [Handoffs](#handoffs). |
| **Resume T06. I tested both layouts on …** | Supply observations in chat. The agent records them, makes any needed revisions and checks completion. |

Use the [repository instructions](../AGENTS.md) with an agent that doesn't automatically read them. You can also run `python3 tools/tasks.py` for the queue, `python3 tools/tasks.py show 6` for one task or `python3 tools/tasks.py next` for the next available task. No service or account is needed to read the tracker.

**After** lists required Done tasks. **Human** describes your part, with a dash for work the agent can finish alone. The AI prepares the review material for each human check. Provide feedback in chat or add it to the handoff. No need to edit two separate lists.

| State | Meaning |
| --- | --- |
| Todo | Unstarted. Available when all prerequisites are Done. |
| Active | Work started. Resume from the latest handoff. |
| Human | Waiting for a specific observation, asset or decision from you. |
| Blocked | A technical dependency or failed check needs resolution. Record the recovery step. |
| Done | All completion checks and requested human checks passed, with evidence below. |

The [production plan](production-plan.md#sequence-and-gates) controls the gates. The [POC rules](poc-rules-profile.md) own turn and reward values. The [decision register](decisions-and-open-questions.md) tracks design choices. This page tracks execution. The later rooms still need authored layouts. Treat sketches, dialogue ideas and timing estimates as proposals until tested. Keep purchases, extra regions, equipment, the launch and the reunion outside this POC.

## 1. Play Bakery with simple shapes

Read [tool setup](tools-and-workflow.md#reproducible-project-setup), [runtime responsibilities](technical-architecture.md#responsibilities), [Bakery Caper](levels/level_bakery_01.md) and [input rules](poc-rules-profile.md#positions-actions-and-input). Use placeholders through the framing decision.

| ID | State | After | AI work | Human | Done when |
| --- | --- | --- | --- | --- | --- |
| T01 | Todo | — | **Start Godot.** Check installed tools. Pin a stable standard Godot version and Compatibility renderer. Create `game/project.godot`, a minimal entry scene, generated-file ignores and run instructions. | — | A clean import and startup smoke test pass. Document the exact commands and version. |
| T02 | Todo | T01 | **Implement Bakery rules.** Build a scene-independent GDScript state and turn resolver. Use the [profile order](poc-rules-profile.md#resolution-order) and [independent verifier](../tools/verify_bakery_spec.py) as references. | — | Engine tests reproduce the [reference trace](levels/level_bakery_01.md#shortest-reference-trace), invalid inputs, capture priority, refresh, expiry and retry. Record both test runs. |
| T03 | Todo | T02 | **Draw the room.** Lay out the [anchors and entities](levels/level_bakery_01.md#layout-and-entities), guard route, exit, objective, footprints, watched boundary and counter. Provide portrait and landscape previews. | — | Both previews show the entire route. Simulated state changes move the actors and update the cues, including at the expiry boundary. |
| T04 | Todo | T03 | **Make Bakery playable.** Wire taps, inspect, Warm, Pick up, Return, Wait, capture, retry and a temporary success panel. Follow [turn presentation](technical-architecture.md#turn-and-presentation-flow). | — | Play through success and capture. Invalid taps cost nothing, rapid taps cannot queue turns and retry resets the attempt. No permanent reward yet. |
| T05 | Todo | T01 | **Prove Android export.** Pin matching templates, SDK and JDK, prepare a debug export, document installation and run a smoke test. | Supply a reference phone, enable access and confirm launch if needed. | Record the reproducible export steps, build ID, Android version and device model. The exported app opens on the phone. |
| T06 | Todo | T04, T05 | **Choose the view.** Export both playable layouts. Prepare the same tap route for each and compare [framing](art-and-animation.md#orientation-and-framing). Fix obvious input problems. | Play both on the phone. Report missed taps, unreadable clues and preferred view. | Record Q01 and prototype Q07 choices, plus Q02–Q03 observations. A complete Bakery run works in the chosen view with safe margins. |

## 2. Make the dragon feel alive

Read [art pipeline](art-and-animation.md#production-pipeline), [proof scope](art-and-animation.md#scope), [Bakery assets](levels/level_bakery_01.md#requested-asset-and-behavior-package) and [asset records](tools-and-workflow.md#asset-provenance-and-license-records). Record sources, rights and exports as assets enter the project. Limit this phase to the proof kit.

| ID | State | After | AI work | Human | Done when |
| --- | --- | --- | --- | --- | --- |
| T07 | Todo | T06 | **Choose a hatchling.** Prepare side-view candidates and show them at the chosen gameplay size against a light and dark background. | Pick a design or identify what needs changing. | One approved reference, palette, silhouette and proportions are recorded for Q06 with an asset manifest entry. |
| T08 | Todo | T07 | **Prepare parts.** Create the editable layered master, fill hidden joints, separate near and far limbs, export transparent pieces and preview rotations. | Review seams and correct any drawing gaps the agent cannot resolve. | Pieces reassemble to match the reference and stay joined across the poses. Source and exports are traceable. |
| T09 | Todo | T08 | **Animate the hatchling.** Assemble the mirrored rig, pivots, shadows, mouth and carry markers. Author [idle, walk and puff](art-and-animation.md#first-three-actions). | — | A repeatable in-engine preview shows starts, stops, turns and puff recovery. Feet, joints and breath origin stay aligned. |
| T10 | Todo | T06 | **Build the room kit.** Prepare reusable floor, wall, foreground trim, oven and hinged cashbox scenes with separate glow, lid and reward effects. | — | Demonstrate [layering and moving parts](art-and-animation.md#static-and-dynamic-room-assembly) in the chosen view. Props change state without replacing a background. |
| T11 | Todo | T09, T10 | **Assemble the visual proof.** Stage the required short sequence with walking, occlusion, puff, oven activation, lid and coin effects. Keep this preview isolated from campaign saves. | — | Export a replayable Android proof covering the [full sequence](art-and-animation.md#scope) in both directions. Provide its launch steps and a review checklist. |
| T12 | Todo | T11 | **Review motion on Android.** Capture performance observations, adjust the rig and repeat the proof as needed. | Watch on the phone. Judge expression, weight, foot sliding, joint gaps and clarity. | Record build, device and results for each [single-scene criterion](art-and-animation.md#single-scene-pass-criteria). All pass before expanding the kit. |

## 3. Prove the kit works twice

Read [room roles](production-plan.md#level-roles), the [authoring playbook](level-authoring-playbook.md), [reusable scenes](technical-architecture.md#content-and-reusable-scenes) and [interaction vocabulary](gameplay-and-progression.md#reusable-interaction-vocabulary). Use the same camera, dragon and setting. Track time spent and new assets where known.

| ID | State | After | AI work | Human | Done when |
| --- | --- | --- | --- | --- | --- |
| T13 | Todo | T12 | **Design Workshop Route.** Write `docs/levels/level_workshop_02.md`. Make the order or timing of a wind mechanism matter. Specify guard, reward owner, exit, prompts, failure and reset. | — | A checked action trace solves the room under the profile. Show an alternative with a different consequence and list genuinely new assets. |
| T14 | Todo | T13 | **Share room definitions.** Resolve Q13 using the simplest Godot content representation for the two layouts. Move Bakery data into it and validate IDs, links and interaction anchors. | — | Both definitions load. Invalid references fail clearly. Bakery still passes its trace using shared rules. No Markdown parser is required. |
| T15 | Todo | T14 | **Add gust.** Implement the authored wind response, clear state cues and a short gust using the existing dragon. | — | Test range, repeat use, guard timing and reset. Gust remains unavailable in Bakery. |
| T16 | Todo | T12 | **Build the shared guard.** Prepare one side-view actor with posted, walking, sniffing and stopping poses. Bind it to [guard state](poc-rules-profile.md#reusable-guard-response) and the existing Bakery resolver. | — | The guard changes pose and post correctly through lure, refresh, expiry and capture. Crossing sprites never triggers extra detection. |
| T17 | Todo | T15, T16 | **Make Workshop playable.** Assemble its layout from the same kit, wire the authored cues and run the room from a test entry point. | — | The player can solve, fail and retry it. Its engine trace matches T13. Record the tested build and actual reuse in the level script. |
| T18 | Todo | T17 | **Check reuse.** Put both rooms on the phone and compare their decisions, asset lists, code and production effort. | Play Workshop without a walkthrough. Explain what you had to figure out. | The [reuse check](art-and-animation.md#reuse-pass-criterion) passes and Workshop presents a distinct decision. Record observed effort, unknowns and any estimate revision in the [plan](production-plan.md#effort-estimates-and-major-risks). |

## 4. Connect the chapter

Read [POC scope](production-plan.md#three-level-poc-scope), [rewards](poc-rules-profile.md#rewards-and-chapter-milestone), [saving and resuming](technical-architecture.md#saving-and-resuming), [story](story-and-world.md) and [audio](audio.md). Read the room scripts created in T13 and T19 as they become available.

| ID | State | After | AI work | Human | Done when |
| --- | --- | --- | --- | --- | --- |
| T19 | Todo | T18 | **Design Champion’s Gate.** Write `docs/levels/level_gate_03.md` with the [boss extension](level-authoring-playbook.md#boss-extension). Combine warmth and gust using the existing mechanisms and guard. | — | Verify a solution, expiry cases, failure, full reset and exit. Each phase has a visible cue. No new combat, rig or permanent checkpoint. |
| T20 | Todo | T19 | **Build the encounter.** Implement the authored phase transitions, champion presentation, nonlethal payoff and exit in the shared room system. | — | Test the solution, repeated actions and retry from each phase. Record the build and results in the script. Only the exit produces completion. |
| T21 | Todo | T18 | **Finish Bakery presentation.** Integrate the [tutorial beats](levels/level_bakery_01.md#exact-dialogue-and-tutorial-beats), family still, inventor and baker portraits, carry overlay, capture and return. | — | Skip, retry and replay behave correctly. The closed box stays attached while walking or puffing. The baker receives it before offering a separate reward. |
| T22 | Todo | T18 | **Show the ship.** Build the camp view, partial funding, visible seat installation and chapter-end replay prompt. Use sample states until connected. | — | Empty, partly funded, built and returning-player views are distinct. The player can see why gold helps the hatchling get home. |
| T23 | Todo | T18 | **Save progress.** Implement one save owner, stable IDs, versioning, resume marker, settings, first-clear claims, unlocks, milestone and [write recovery](technical-architecture.md#completion-transaction). | — | Real file tests cover fresh load, reload, invalid data, backup recovery, duplicate commit, replay, failed write plus retry and competing settings writes. |
| T24 | Todo | T20, T21, T22, T23 | **Connect all three rooms.** Wire start, continue, camp, unlocks, retry, abandon, replay, pending-save UI and chapter completion. | — | A fresh run reaches the seat once. Reload and replay keep the correct total. The save-failure panel preserves the result and blocks destructive navigation until retry succeeds. |
| T25 | Todo | T18 | **Prepare sound.** Draft a Suno brief, select a quiet loop and family motif, prepare reusable effects, edit loops and log [rights and sources](tools-and-workflow.md#asset-provenance-and-license-records). | Choose the music and supply eligible official downloads and confirmation of rights for private account material. | Audition clean repeats and effects. Each used file has a source, editable master, export and rights record. Keep private receipts out of Git. |
| T26 | Todo | T24, T25 | **Mix and synchronize.** Wire [sound families](audio.md#sound-effect-families) to action events, separate volume controls and saved mute settings. | — | Cue checks show one playback per event. Music continues across turns. Controls persist and every key cue has a visual counterpart. |
| T27 | Todo | T26 | **Handle interruptions.** Implement Android Back, pause, background, resume and cold restart during actions, champion phases and pending saves. | — | Automated tests and a reproducible device checklist cover the [lifecycle contract](technical-architecture.md#player-facing-behavior). No repeated turn, cue or claim. Unfinished attempts restart only on cold launch or explicit restart. |
| T28 | Todo | T27 | **Verify the integrated build.** Run each script’s solution through actual game logic. Test bad inputs, failures, duplicate claims, replays and recovery. Export one identified Android candidate with test instructions. | — | Document commands, build ID and results. All three scripts reference the matching profile and tested solution. Record unresolved issues separately from passes. |
| T29 | Todo | T28 | **Test on Android.** Exercise the candidate offline, inspect layout and performance, run interruption and save tests, fix failures and rebuild as needed. | Play through on the phone. Test app switching, process restart, speaker, headphones and muted play. Report device, build and observations. | The same candidate passes [runtime checks](technical-architecture.md#verification-when-implemented), [audio checks](audio.md#audio-acceptance) and the full chapter on device, including interrupted champion phases and a single saved seat. |

## 5. Watch players and decide

Use the [playtest questions](production-plan.md#playtest-questions) and [POC pass criteria](production-plan.md#poc-pass-criteria). Time the first run, including retries. The opening, three rooms, camp visits and seat reveal should be measured separately where practical. The earlier playtime estimate is a hypothesis.

| ID | State | After | AI work | Human | Done when |
| --- | --- | --- | --- | --- | --- |
| T30 | Todo | T29 | **Observe first plays.** Prepare a short neutral test script and anonymous note sheet. Summarize the observations, time per room, retries, hints, missed taps and confusing moments. | Arrange real players. Watch without coaching, record where help was needed and ask what the gold is for and whether they want another room. | Actual observations identify build, sample size, playtimes and which decisions players understood. Record issues even if the POC falls short. |
| T31 | Todo | T30 | **Review the POC.** Match each pass criterion to evidence. Compare observed effort per room and asset against the plan, list unknowns and recommend what to fix, cut or extend. | Decide whether to revise, reduce, stop or extend. | Record the decision, issues and updated estimate in the owning docs. If anything failed, identify tasks to reopen and retest. Completing this review alone never certifies the POC or starts more levels. |

## Handoffs

Append a short entry after each work session. Start with `- T01 YYYY-MM-DD —` using the real ID and date. Include changed paths, checks and results, build/device if relevant, any measured effort and the next step. For Human or Blocked give precise instructions and what evidence is missing. For Done point to passing evidence and any required human observation. Keep earlier entries when reopening a task.
