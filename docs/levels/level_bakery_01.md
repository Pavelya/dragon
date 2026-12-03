# Bakery Caper

## Identity and status

| Field | Specification |
| --- | --- |
| Level ID | `level_bakery_01` |
| Script revision | `0.1`, authored 2026-12-03 |
| Kind | Ordinary introductory room; no boss phases |
| Authoring status | Ready for blockout under the referenced provisional rules; not playtested or ready for production art |
| Rules profile | [`poc-rules-0.1`](../poc-rules-profile.md) |
| Campaign / region / chapter | `campaign_main` / `region_village_workshops` / `chapter_first_coins` |
| Placement | First of the three POC levels; before `level_workshop_02` |
| Build tested | None. The independent abstract specification check is recorded below. |

This is the complete first authoring specification, not Godot code or an implemented scene. The mechanic sequence is concrete enough to block out; camera orientation, final visual design and device usability still require their existing production gates.

### Supporting-document contract

| Supporting document | Applied here |
| --- | --- |
| [Vision and scope](../vision-and-scope.md) | Kindness is playable; the family goal motivates the gold. |
| [Story and world](../story-and-world.md#opening-caper-example) | The bakery premise, inventor continuity, confiscated property and voluntary reward. This script owns the detailed staging/dialogue for this room. |
| [Gameplay and progression](../gameplay-and-progression.md) | Warmth, direct interaction, gentle capture and permanent ship progress. |
| [Level-authoring playbook](../level-authoring-playbook.md) | IDs, state-based rules, beats, objectives, intended solution and review structure. |
| [POC rules profile](../poc-rules-profile.md) | Exact movement/action costs, lure countdown, capture priority and reward eligibility. |
| [Technical architecture](../technical-architecture.md) | Logical outcomes precede presentation; completion goes through the shared save transaction. |
| [Art and animation](../art-and-animation.md) | One side-on view, prepared cutouts, attachment markers, restrained lighting and Android visual gate. |
| [Audio](../audio.md) | Reusable offline cues, clean loops, independent controls and sound-off comprehension. |
| [Tools and workflow](../tools-and-workflow.md) | Editable sources, integration before batch generation and asset provenance records. |
| [Production plan](../production-plan.md#three-level-poc-scope) | One region, one guard archetype, two interactive prop types and minimal story presentation. |
| [Decisions and open questions](../decisions-and-open-questions.md) | Provisional POC answers are distinguished from unvalidated final-game choices. |
| [Research and sources](../research-and-sources.md) | Evidence for the production approach; no borrowed game content or unverified market claim. |

## Purpose and entry

**Player-facing goal:** bring the baker's confiscated cashbox back to the bakery door.

Teach moving between visible footprints, inspecting an object, using a small warm breath, recognizing a distraction window, recovering an object and completing a room. Establish that the dragon earns its own reward after returning someone else's money.

Required prior knowledge and equipment: none. Gust, food, shops, armor, consumables, optional collectibles and a scoring/rating system are absent from this level. Ready-to-bake loaves are already inside the oven; they are scenery, not a cooking or food-inventory task.

The inventor's brief introduction occurs before playable input inside this level's entry presentation. It is not a fourth prologue level and does not require another animated actor. The dragon's earlier hatching is communicated by a shell/family still rather than a playable hatching sequence here.

On a new POC save, this level is available and the ship fund is empty. A completed level can be replayed using the profile's already-claimed reward behavior.

## Layout and entities

### Logical layout

All player anchors lie on one visible horizontal floor, ordered left to right:

```text
A return/start -- B doorway -- C bench -- D oven -- E safe threshold -- F watched approach -- G cashbox
```

Only neighboring anchors in that line are connected, in both directions. There are no diagonal edges, shortcuts, stairs, jumps, depth lanes or hidden interactions across the room. One edge is one move under the shared profile, regardless of drawn pixel length.

| Anchor | Purpose and placement | Initial player access |
| --- | --- | --- |
| A | Door-side return point and start; `exit_a` is attached here. | Safe |
| B | Walk through the doorway trim; tests ordinary foreground ordering. | Safe |
| C | Clear floor beside a static bench; provides an approach to the oven. | Safe |
| D | Oven interaction position, facing the oven mouth. | Safe |
| E | Last safe anchor before the visibly watched area. | Safe |
| F | Approach to the cashbox inside the watched zone. | Captured after a valid arrival while guard is posted |
| G | Cashbox interaction position, also inside the watched zone. | Same detection rule as F |

Two additional NPC staging anchors are `guard_post` beside the cashbox counter and `guard_oven` near the oven. Their authored lateral connection runs behind the counter. They are not player anchors or a second playable floor. The guard keeps its side-facing rig; draw order supplies occlusion without a camera change or front/back walk set. There are seven player anchors and two NPC anchors in total.

The guard's capture set is **{F, G}**. Capture follows that logical set and state, not the sprite's physical proximity during its presented walk. Its route cannot block a legal player edge through incidental animation overlap.

### Camera and readable information

Use the fixed side-on composition from the art specification. Preserve the left-to-right graph in either orientation tested during blockout. All anchors, the oven, cashbox, posted guard and return point must fit in the safe play area at normal framing. If portrait makes the faces, targets or watched boundary too small, test landscape before approving art; do not solve the problem by scrolling or cropping the puzzle.

Show adjacent move targets as footprints, the watched F/G area with a boundary and “WATCHED” indication, the cashbox objective marker, and the return marker at A. Use shape/text in addition to color. While lured, show the guard's attention at the oven and the actions-remaining indicator. The player can inspect and read indefinitely.

Foreground doorway trim may cover a small part of the dragon at B, but may not hide the foot target, face, clue or hazard boundary. Background detail stays quieter than actionable objects.

### Entity roster

All type and asset references below are requested definitions, not claims that files already exist.

| Instance ID | Type / role | Position / initial state | Accepted interaction |
| --- | --- | --- | --- |
| `dragon` | `hatchling`; player | A; idle, empty-handed | Shared movement, inspection, Wait, warmth and direct interaction |
| `guard_a` | `guard_posted_lured`; the prince's posted guard | `guard_post`; posted, lure counter 0 | Indirect oven lure only; no attack, conversation tree or bribe |
| `oven_a` | `oven_lure`; useful heat mechanism | Interaction at D; cold, prepared loaves present | Warm breath at D; repeat warming is allowed |
| `chest_a` | `portable_cashbox`; baker-owned quest object | Interaction at G; closed, state `at_G` | Recover at G while `at_G`; no separate loot action |
| `exit_a` | Standard return/exit marker | A; return action disabled until cashbox carried | Return cashbox at A |
| `story_inventor` | Existing helper role | Portrait/still UI only | Entry/completion text; no room actor or route |
| `story_baker` | Cashbox owner | Portrait/still UI at entry and return | Text/return presentation only; no additional animated rig |

The oven and cashbox are the two interactive prop types. The door is static architecture with a standard exit marker. The counter, bench and loaves are noninteractive dressing.

### Attempt state

| Field | Initial value | Allowed change |
| --- | --- | --- |
| `player_anchor` | A | Adjacent movement |
| `turn_index` | 0 | Increment once per valid action |
| `oven_state` | `cold` | First warmth sets `warm`; remains warm until retry |
| `lure_remaining` | 0 | Warm starts/refreshes the profile window; later valid actions tick it down |
| `guard_state` / NPC anchor | `posted` / `guard_post` | Derived from whether lure counter is positive |
| `cashbox_state` | `at_G` | `at_G` → `carried` → `returned` on an eligible return |
| `attempt_status` | `planning` after briefing | Resolution/presentation, captured, pending completion or complete |
| Tutorial/beat markers | Unseen | Session/attempt presentation repetition only; not a checkpoint |

No random state, optional objective, hidden chest contents, damage, hunger or consumable count affects the puzzle. Retry restores this entire table, apart from the session preference to suppress the long briefing. Already saved campaign progress is separate.

## Outcomes and rewards

**Required objective:** recover the cashbox and return it to its owner at A. Pickup alone does not complete the level.

**Completion candidate:** valid Return action with player at A and `cashbox_state == carried`. Under the profile's resolution order, a noncaptured candidate sets the logical return/result and enters the shared completion transaction. The actual level cannot capture at A, but it still uses the shared capture-before-completion rule.

**Failure:** capture after resolution while the guard is posted and the player is at F or G. This ends the attempt without injury or a permanent loss. There is no countdown in seconds and no independent loss condition for the oven cooling.

**Optional goals:** none. Inspection, flavor text and a longer route do not add mandatory predicates, bonuses or stars.

Reward key: `level_bakery_01.main_reward`, with amount and first-clear/replay policy owned by the [profile reward table](../poc-rules-profile.md#rewards-and-chapter-milestone). The reward is a separate voluntary payment. Do not pour the cashbox's recovered contents into the ship fund.

On first successful commit, record this level's completion and claimed reward key, add its eligible gold, unlock the next level, and set story flags `bakery_cashbox_returned` and `inventor_introduced`. Clear the active-room resume marker in the same transaction. The flags describe completed story history, not intermediate room positions.

For a fresh save, the resulting camp display is **10 / 30 committed gold**, derived from the profile. The seat blueprint remains incomplete. The chapter's visible construction occurs after the later levels meet the shared milestone condition, not after this first payment.

## Rules and presentation

The profile owns action validation, turn order, timer arithmetic and capture priority. The following binds those rules to this room.

| Rule ID | Trigger and conditions | Logical effects | Scope/repetition and presentation |
| --- | --- | --- | --- |
| `room_enter` | Enter this room | Initialize attempt state; persist only the room-entry resume metadata through the app | Each new attempt; entry presentation does not advance turns |
| `move_adjacent` | Valid adjacent footprint tap | Change `player_anchor` by one graph edge | Repeatable; walk/start-stop and matched foot cues |
| `warm_oven` | Warm action at D targeting `oven_a` | Set oven warm; activate/refresh `guard_a`'s lure and move its logical position to `guard_oven` | Repeatable; profile refresh never stacks or grants rewards; emit mouth puff, oven glow and scent cue |
| `recover_cashbox` | Recover action at G while cashbox is `at_G` | Set cashbox `carried` | Once per attempt; attach the same closed cashbox scene to the body carry marker; no permanent gold |
| `return_cashbox` | Return action at A while cashbox is carried | Create completion candidate; if accepted, mark returned and invoke completion transaction | Terminal attempt result; detach to return ledge in presentation; reward logic is not in this animation |
| `lure_expires` | Profile counter reaches zero | Restore posted guard and `guard_post` before detection | Repeatable after another lure; guard return motion and watched-zone feedback |
| `captured` | Shared detection finds player in {F,G} with posted guard | End attempt; discard completion candidate if any | Terminal; guard stop gesture, dragon flinch, Retry/return-to-camp panel |
| `invalid_interaction` | Any failed predicate, including repeat Recover or empty-handed Return | No puzzle state change or turn | Repeatable; brief explanation only |

The warmed oven remains visually warm when the lure expires; the guard has finished attending to it. Another controlled puff renews its aroma and resets the lure. There is no limited bread supply or hidden cooldown. Warming while carrying is legal and uses the same mouth marker with the carry overlay maintained.

### Exact dialogue and tutorial beats

All text below is authored working English copy, not recorded speech or final localized text. Role labels avoid locking character names. Prompts are concise starting copy for phone-size review.

| Beat ID | Trigger / input behavior | Text and performance |
| --- | --- | --- |
| `brief_family` | Fresh entry before planning; skippable card | Shell/family still and inventor portrait. Inventor: “Your family is out there. We can turn your shell into a ship.” |
| `brief_gold` | Next entry card; same still, no new scene | Inventor: “Gold carries starfire. Every honest coin gets us closer.” |
| `brief_baker` | Final entry card; show baker portrait, cashbox and cold oven | Baker: “The guard took my cashbox. He calls it protection. Now my oven is cold, too.” Guard bubble: “Orders are orders.” Objective: “Return the baker's cashbox.” |
| `teach_move` | Planning begins; nonmodal hint until first valid move | “Tap a nearby footprint to move.” Highlight the next footprint; other controls remain consistent with the shared profile. |
| `teach_oven` | First arrival at D; no turn | “Prepared loaves. A little warmth would help.” Highlight oven; selecting it reveals the **Warm** action. Do not consume a turn for this inspection. |
| `bread_lure` | First resolved warmth in the attempt; pause only presentation/input | Guard turns/sniffs: “Is that… fresh bread?” Then the guard walks behind the counter to its oven anchor. Hint: “He is busy for {remaining_actions} actions. Thinking takes no actions.” Show the counter at its full starting value. |
| `repeat_warm` | Later resolved warmth | Short sniff/walk-or-idle response without repeating the full dialogue card. Refresh indicator and scent; no reward cue. |
| `teach_recover` | First arrival at G with cashbox present; no turn | “The baker's savings. Bring the whole box back.” Context action: **Pick up**. |
| `box_recovered` | Resolved pickup | Dragon looks at the closed box, tucks it against its body. Objective changes to “Return to the bakery door.” Highlight A without issuing a move. |
| `empty_return` | Inspect/use exit at A without cashbox | “Bring the baker's cashbox here.” Return button remains disabled; no departure/completion is implied. Pause menu can still abandon the attempt. |
| `lure_last_action` | Counter becomes 1 | Nonmodal message: “Guard returns after your next action.” Keep watched area legible. Reading the message has no cost. |
| `lure_over` | Counter becomes 0 | Guard returns to its post. Message: “The guard is watching the cashbox again.” |
| `capture_result` | Resolved capture | Guard raises a stopping hand: “Back outside, little one.” Dragon flinches without being hit. Panel: “Spotted! No harm done.” Buttons: **Retry**, **Return to camp**. |
| `return_owner` | Accepted completion, in the completion presentation | Closed box is set on the return ledge; baker portrait appears and the lid can open toward the owner. First-clear baker line: “My savings! Thank you. This is for your journey.” Reward coins come from a separate small purse/graphic. |
| `gold_banked` | Save commit succeeds | First clear: show the eligible reward and new fund total, then camp. Inventor: “A little closer to home.” Replay: “The baker remembers your kindness.” Show “Reward already collected” with no new coin transfer. |

Every entry card, tutorial pause and line consumes zero turns. Skip dismisses presentation only; it does not move the dragon, reset/decrement the counter, mark a level complete or claim a reward. After a successful action, the resolved state already exists; dismissing its beat only releases presentation. Input-gated beats resume the same planning state once closed.

Within the same process, Retry suppresses the long family/baker briefing and returns directly to A with the objective and useful contextual hints. A cold restart of an unfinished first clear may replay its skippable briefing. On a completed-level replay, use a short “Replay: return the cashbox” label and the profile's no-extra-reward state.

### Completion, pause and recovery details

After accepted Return, block world actions and keep one pending result while the save service commits the profile reward, completion, flags, unlock and resume change. The return staging can begin, but the gold-bank confirmation and Continue control appear only after a successful write.

If the write fails, retain that pending result and show “Couldn't save progress. Retry saving.” Retrying the write uses the same result/claim key. Do not rerun Return, replay a gold award callback or silently pretend that the progress is durable. A forced termination before any successful commit can only restore the older saved progress.

During an active, uncompleted attempt, Pause/Android Back opens a paused menu with **Resume**, **Restart room** and **Return to camp**. The latter choices explain that this room will restart; they bank no unfinished reward. Restart immediately rebuilds the initial state, while return to camp clears the active resume marker through the app's navigation save without claiming a completion. There is no manual save slot or checkpoint option.

While a completion commit is pending or waiting for save retry, that normal navigation menu is unavailable: Back shows the saving/retry state, and Restart/Return to camp are disabled. Keep the pending result stable until the write succeeds; then offer the normal completion/camp controls. Background pause remains possible, but must not launch a competing resume-marker write. Campaign, navigation and settings writes are serialized through the shared save service so an older snapshot cannot overwrite the completion. A forced OS termination can still lose an uncommitted result as described above; the UI makes no contrary guarantee.

If the app process survives backgrounding, pause and resume the same room state, presentation position and counter without re-firing cues. If it is killed during an unfinished attempt, restart this room at A on next launch, retaining earlier committed campaign facts. If completion was committed before termination, load the completed campaign/camp state and do not replay the reward transaction merely because its presentation was interrupted.

## Intended solution and alternatives

### Shortest reference trace

The counter values below are derived from `poc-rules-0.1`. They are remaining **subsequent valid actions**, not seconds. NPC position is derived from the guard state.

| Turn | Action | Player | Counter after resolution | Cashbox | Outcome |
| --- | --- | --- | --- | --- | --- |
| 0 | Finish/skip briefing | A | 0 | At G | Planning; guard posted |
| 1 | Move B | B | 0 | At G | Safe |
| 2 | Move C | C | 0 | At G | Safe |
| 3 | Move D | D | 0 | At G | Oven in range |
| 4 | Warm oven | D | 8 | At G | Guard lured; activation does not tick |
| 5 | Move E | E | 7 | At G | Safe threshold |
| 6 | Move F | F | 6 | At G | Watched anchor safe while lured |
| 7 | Move G | G | 5 | At G | Cashbox in range |
| 8 | Pick up | G | 4 | Carried | No permanent reward yet |
| 9 | Move F | F | 3 | Carried | Still lured |
| 10 | Move E | E | 2 | Carried | Clear of watched zone |
| 11 | Move D | D | 1 | Carried | Warning; safe position |
| 12 | Move C | C | 0 | Carried | Guard returns; player remains safe |
| 13 | Move B | B | 0 | Carried | Safe |
| 14 | Move A | A | 0 | Carried | Return available |
| 15 | Return cashbox | A | 0 | Returned | Complete and commit eligible result |

### Alternatives, errors and recovery

- The player may inspect any visible entity, read a prompt or pause at any point without consuming the window.
- Extra safe movement, Wait or a repeat warming at D is allowed. A refresh replaces the window, so the player can retreat and try again without losing permanent progress.
- Two extra Wait actions on the chest route still permit the last step from F to E on expiry. More delay can cause capture; this is a turn-based timing lesson, not real-time pressure.
- Moving to F before warming is a legal but unsafe move and captures. The boundary is visible beforehand; do not hide the first failure behind an animation race.
- At G with one action left, every next valid action captures: moving reaches watched F, waiting stays at G, and pickup still leaves the player at G. Show the existing warning and keep Retry available. Do not describe every live state as still winnable.
- At E with zero remaining, the player is safe and can walk back to D to warm again. Returning without the cashbox cannot end the level.
- Re-selecting a recovered cashbox, selecting a distant prop or tapping a nonadjacent anchor gives information without ticking the timer or duplicating the object.

## Production and review

### Requested asset and behavior package

The IDs below are production requests to enter in the asset manifest, not existing file paths or licenses. Use the existing [tool/provenance process](../tools-and-workflow.md#asset-provenance-and-license-records); the art document remains the owner of source preparation and rig budgets.

| Request ID | Needed here | Reuse / limit |
| --- | --- | --- |
| `actor_hatchling` | Idle, side walk with starts/stops, warm puff and a restrained startled reaction | One reusable rig, mirrored for direction; no new view or full-frame generation per turn |
| `pose_hatchling_cashbox_hold` | Tucked forearm overlay and body carry marker | Keeps ordinary idle/walk/puff working with the box; requires fit testing, not a second character rig |
| `actor_guard` | Posted idle, side walk, sniff/lured idle and stopping-hand pose | One guard rig and `guard_posted_lured` behavior for reuse |
| `prop_bakery_oven` | Structure/interior plus separate ember/flame and glow; warm interaction marker | One useful-heat prop; no cooking simulation |
| `dressing_ready_loaves` | Prepared loaves inside the cold oven | Static cosmetic dressing; no collectible food |
| `prop_bakery_cashbox` | Base, hinged lid and simple interior | Same scene at G, carried and on the return ledge; closed during transport |
| `kit_bakery_room` | Back wall, floor strip, window, oven surround, counter front, doorway back/front and return ledge | Small modular scenery set; repeated placements are not new drawings |
| `story_shell_family` | One small shell/family keepsake still | Minimal opening, no full family rig or new cinematic location |
| `portrait_inventor`, `portrait_baker` | Static text-card portraits/stills | No extra animated NPCs or free-roaming behavior |
| `fx_warm_puff`, `fx_bread_scent`, `fx_reward_coins` | Mouth-attached breath, oven-attached scent, separate reward feedback | Small reusable textures/particles; do not encode timers or reward logic |
| `ui_poc_room` | Footprints, watched boundary, counter, objective/return marker and contextual/pause controls | Shared UI with text/shape alternatives to color |

A portable cashbox is an intentional production choice. Attach it to the dragon's body marker after pickup and hold the forearms with the overlay while legs keep the normal walk cycle. At return, detach it to the ledge. Opening the lid there demonstrates the prop animation without suggesting the dragon stole its contents. Mirroring and warming while carrying must be checked in the complete scene.

### Animation, light and audio cues

The following are presentation targets for first blockout, not gameplay clocks or approved final timings:

| Cue | Presentation target and synchronization |
| --- | --- |
| `anim_move_edge` | Approximately 0.3–0.5 seconds per edge, with the cycle matched to drawn distance and planted feet; do not advance extra rule turns during the clip. |
| `anim_warm` | Approximately 0.6–0.9 seconds: look/prepare → mouth puff → settle with tail follow-through. Emission originates at the mouth marker. |
| `anim_guard_lure` / `anim_guard_return` | A short head turn and lateral walk between NPC anchors; complete before accepting the next world action. No intermediate detection sweep. |
| `anim_pickup_return` | Brief lean/hand overlay and prop attachment/detachment, with cashbox clink at contact. No extra logical pickup at animation end. |
| `anim_capture` | Stopping hand and flinch, without a strike, injury, chase sequence or ragdoll. |
| `light_oven_warm` | Separate local glow changes with the resolved oven state. Use neutral/top-biased character shading and contact shadows; no normal-map requirement. |
| `music_puzzle_light` | One quiet reusable loop; do not restart it every turn or create a new tension track for every counter change. |
| `music_family_motif` | Brief intro/camp treatment, potentially edited from the same material; no full soundtrack generation is needed here. |
| `sfx_step`, `sfx_warm`, `sfx_oven`, `sfx_box`, `sfx_notice`, `sfx_reward`, `sfx_ui` | Reusable small cue family; contacts/emission match animation events, outcome cues match resolved results, and duplicate event subscriptions must not double-play them. |

All critical state is visible when muted. Do not rely on the guard's sniff sound to announce the lure, or music to explain danger. Under the audio specification, pause stops unexpected background playback, music/effects controls persist, loops are checked over repeated listening, and original permitted downloads/editable sources are recorded before anything ships.

### Verification record and required checks

The independent model in [verify_bakery_spec.py](../../tools/verify_bakery_spec.py) formalizes player anchor, carrying state and lure counter. It deliberately omits art, cosmetic oven state, timing of presentation and filesystem behavior. It is manually matched to this revision; it is not a Markdown parser, runtime content schema or test of a Godot implementation.

Run from the repository root:

```sh
python3 tools/verify_bakery_spec.py
```

The recorded abstract result for this revision is a 15-action shortest clear, 98 reachable nonterminal states, 96 from which completion remains possible without retry, and two explicitly signaled missed-deadline states at G with one action left. All states still have the separate system Retry path. Check output and the authored rules together when revising either file.

| Case | Expected check |
| --- | --- |
| No warmth | Entering F is captured; no permanent reward. |
| Reference trace | The table above reaches successful return in 15 valid actions. |
| Expiry boundary | Move from F to E on expiry survives; remaining in or arriving at F/G on expiry captures. |
| Refresh | Warming at D resets the counter without stacking, duplicate story rewards or a new turn from the prompt. |
| Invalid/repeated action | State and counter unchanged for nonadjacent/out-of-range input, empty Return and repeat pickup. |
| Completion race | Capture has priority over a completion candidate in the shared resolver; this room's A is safe by construction. |
| Reward identity | First clear claims the configured key once; repeat commit and later replays do not add another payment. |
| Retry/abandon | Rebuild initial room state; no quest object or incomplete reward persists. Previously committed campaign facts remain. |
| Foreground/carry | Body, box, mouth effect and contact shadows stay aligned in both directions and when passing the doorway trim. |
| Sound off / pause | Objective, watched zone and counter remain understandable; reading, backgrounding and skipping add no turns. |
| Pending-save failure | Retrying a failed write preserves the same completion result and never double-banks gold. |
| Process termination | Before commit: restart room; after commit: completed campaign state without a second payout. |

The abstract model checks rule properties and a conceptual reward ledger only. Real save writes, Android lifecycle, phone-size touch targets, orientation, animation appeal, cue synchronization and player comprehension are **not tested yet**. Record those results against an actual blockout/build before advancing the authoring status. No art, audio or Android package has been generated as part of this script.

### Documentation-test findings

Authoring this room required explicit shared answers for navigation/action cost, lure activation and expiry, capture/completion order, replay reward eligibility and the POC milestone budget. Those choices now live in the versioned profile rather than being hidden local rules. It also exposed the need to budget a carry attachment and to identify the return marker separately from the two interactive props.

The remaining production questions are real validation work: orientation/readability (Q01), final rig/view quality (Q06), engine/device setup (Q07), player experience (Q08) and actual save recovery (Q09). They do not leave this level's action sequence undefined, and the abstract check does not claim to resolve them.
