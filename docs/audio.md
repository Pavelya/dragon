# Audio

Status: **working baseline, pending the first playable scene**. No soundtrack, sound library, voice performance, or in-engine mix is implemented or approved by this document.

This is the source of truth for music direction, sound cues, loop preparation, mixing, and audio acceptance. [Story and world](story-and-world.md) owns the narrative meaning of the family message. [Art and animation](art-and-animation.md) owns the visual actions to which cues attach. [Technical architecture](technical-architecture.md) owns app lifecycle and game state. Tool access, licensing, asset records, and dated service limits belong to [Tools and workflow](tools-and-workflow.md) and [Research and sources](research-and-sources.md).

## Direction

Audio should reinforce a gentle, curious protagonist, a playful fairy tale, and the desire to reach home. Suspense can be sneaky or comic without making routine play frightening or suggesting graphic violence.

Use a recognizable family-lullaby melody as the musical connection between the family message, camp, and reunion. Its final notes, instrumentation, and arrangement are creative work still to be developed. It should remain recognizable in a simpler home arrangement and a fuller ending arrangement.

Candidate instrumentation includes warm chimes or flute for intimacy, plucked instruments for sneaking and exploration, and restrained comic brass for the supposed heroes. These are starting directions rather than a final genre specification. Keep the mix light enough for repeated short sessions and clear sound effects.

Full voice acting is outside the initial scope. Brief nonverbal dragon reactions can be considered if they can be produced consistently and remain pleasant when repeated. Essential story information must be available visually.

## Initial music set

Aim for four musical roles plus short outcome cues. A role is not a promise of a separate long song; arrangements or edited sections can share material where appropriate.

| Role | Intended use | Character |
| --- | --- | --- |
| Home/menu | Menu, camp, and quiet ship-building moments | Safe and intimate; establishes the family motif |
| Playful exploration/sneaking | Ordinary puzzle rooms | Curious, light, and unobtrusive during thought |
| Comic tension | A guard alert or an authored escape/champion sequence | A clear rise in urgency without becoming harsh |
| Finale/reunion | Completion and the family payoff | A fuller resolution of the established motif |
| Short outcome cues | Success, a retry, and major construction milestones | Brief and emotionally distinct; avoid punitive failure stings |

The first scene only needs enough music to assess the direction and mix. Do not commission or generate the complete set before the production proof establishes the scene's pacing.

Music changes should follow meaningful game states. Turn-based planning does not require restarting a track on every action. Avoid abrupt resets, competing melodies, and long musical delays before the player can act again.

## Sound-effect families

Build a small reusable library around actions and materials, rather than unique effects for every level.

| Cue family | Purpose and synchronization |
| --- | --- |
| Foot contact | Support the visible step and material; synchronize with the foot landing rather than an unrelated timer |
| Breath preparation and puff | Convey a small effort, then align emission with the mouth marker and visible breath |
| Furnace activation | Connect successful interaction with a change in flame or glow |
| Door, lever, and chest | Make the object's state change clear; align the click, creak, or opening sound with the action |
| Gold pickup and deposit | Provide a satisfying reward signal; control repetition when many coins arrive together |
| Ship construction | Mark a meaningful construction change, with more emphasis than an ordinary coin |
| Guard notice and attempted capture | Communicate the relevant state with comic or readable feedback |
| Retry and success | Distinguish outcomes without making a failed attempt feel severe |
| Interface | Give restrained confirmation for buttons and selections |
| Ambient detail | Optional low-level room character, such as a furnace or occasional environmental sound |

Repeated effects need controlled variation and restrained volume. A coin burst should not produce an uncontrolled stack of equally loud sounds. Keep ambience subordinate to actions and puzzle feedback.

## Creation and editing workflow

Suno is the proposed source for original instrumental music ideas, with Audacity for editing. Tool and commercial-use conditions are governed by [Tools and workflow](tools-and-workflow.md); this document does not establish a license merely because a track has been generated.

For each selected piece:

1. Retain the original permitted download and its asset record.
2. Choose a section whose melody and energy suit its intended use.
3. Edit the start and end into a clean loop, working with musical phrasing and crossfades where appropriate.
4. Check for clicks, unwanted vocals, sudden level changes, a conspicuous restart, and distracting artifacts.
5. Listen through several repetitions beneath representative sound effects.
6. Retain the editable project and an edited master alongside the game-ready export.

Generation alone does not guarantee a seamless loop. Stem editing is optional and should be used only when the available tools and source material make it useful; the baseline does not assume access to every Suno editing surface.

Preserve original downloads and editable audio sources. Use edited WAV masters where useful, then select engine-ready encoding and import settings through listening and device tests. Final sample rates, compression settings, loop lengths, and loudness targets remain implementation choices; no arbitrary numerical standard is established here.

For short effects, favor consistent source recordings, properly cleared material, or deliberately authored sounds over unrelated clips with noticeably different acoustic character. Retain provenance in the same asset records used for music.

## Playback and player controls

All shipped audio must be available offline with the game. Production does not require runtime generation, an audio-service account, or an external download to hear the soundtrack.

Provide independent music and sound-effect volume/mute controls. Interface effects can share a sound-effect control unless testing establishes a useful reason to separate them. Organize playback so music and effects can be mixed independently.

No essential puzzle information may be available only through audio. Guard alerts, successful activations, rewards, and outcomes need visible counterparts. The game must remain understandable while muted.

App switching, interruption, and resuming must follow the lifecycle policy in [Technical architecture](technical-architecture.md). Audio should not continue unexpectedly while the game is paused or backgrounded, and returning should not trigger duplicate action sounds. Persistent settings and their storage also belong to that architecture.

Synchronize effects with the visual or gameplay event that produces them. A timed animation event or a defined action event is preferable to a separate room-specific delay that can drift when the animation changes. The implementation must avoid playing the same cue twice when one action has both gameplay and visual notifications.

## Audio acceptance

The first playable scene should establish that:

- The musical direction supports the character and scene without tiring the listener during repeated play.
- Loops repeat without audible clicks, abrupt changes, or an obvious unwanted restart.
- Breath, footsteps, and prop sounds align with their visible actions.
- Rewards remain satisfying without overpowering the mix when several occur together.
- Music and effects controls work independently, and gameplay remains clear when muted.
- Backgrounding and returning to the app behave correctly without unexpected playback or duplicate cues.
- Audio remains intelligible on a phone speaker as well as headphones, with no audible clipping in representative combinations.
- Original files, editable sources, game-ready exports, and rights records can be traced for every shipped sound.

[Production plan](production-plan.md) owns scheduling and milestone progression. Broader soundtrack production should follow the first-scene evaluation rather than precede it.
