# Research and sources

This document owns the external evidence, dated platform/tool facts, comparable-game findings, and limits of the research. It records research checked on **2026-12-02**. Recheck mutable requirements, plans, licensing, and integrations before relying on them for a purchase or release.

The game specifications in the other documents are design choices and working proposals. A source establishing that a technique or game exists does not validate our implementation, art quality, target audience, revenue, or schedule.

## Comparable Android games

| Official reference | Relevant finding | Implication for The Smallest Hoard |
| --- | --- | --- |
| [Dragon Hills](https://play.google.com/store/apps/details?id=com.rebeltwins.dragonhills&hl=en-US) | A princess rides a dragon on a revenge mission against knights, with destructive action and upgrades. | Reversing familiar fairy-tale roles is already present in Android games. The stranded hatchling, misunderstood hoard, family goal, and gentle solutions should provide this game's identity. Destructible terrain is outside our baseline. |
| [Hungry Dragon](https://play.google.com/store/apps/details?id=com.ubisoft.hungrydragon&hl=en) | Free-roaming dragon action centers on eating and burning, with creature progression and costumes. | Study expressive dragon movement and collectible feedback; our proposed tone and nonlethal interactions serve a different fantasy. A large 3D world or dragon collection would expand scope. |
| [King of Thieves](https://play.google.com/store/apps/details?id=com.zeptolab.thieves.google&hl=en_US) | Treasure collection and trap navigation combine with dungeon defense and competitive multiplayer. | Compact treasure rooms are a useful mechanical reference. Multiplayer, guilds, and player-created dungeons are not part of this game's scope. |
| [Dadish](https://play.google.com/store/apps/details?id=com.thomasyoung.gooddadish&hl=en_US) | A humorous family-reunion objective connects authored platform levels and short character exchanges. | A personal family goal can connect simple levels without extensive dialogue or cinematics. Its precision platforming is not the selected puzzle baseline. |
| [Bring You Home](https://play.google.com/store/apps/details?id=air.com.alikestudio.bringyouhome&hl=en&gl=us) | A small alien pursues a relationship-driven rescue through visual puzzles and playful outcomes. | Affectionate visual storytelling can carry conflict without conventional combat. Bespoke outcomes require content work; we intend to favor reusable interactions. |
| [Mekorama](https://play.google.com/store/apps/details?id=com.martinmagni.mekorama&hl=en_US) | A tiny robot tries to get home through compact mechanical diorama puzzles. | Small self-contained spaces can support a homeward journey. A 3D camera, editor, or elaborate perspective-puzzle system is not required for our selected approach. |

These listings establish comparable premises and mechanics. Download totals, ratings, production budgets, acquisition costs, and estimated revenues were not used to forecast this game's performance. Audience demand and willingness to pay remain unvalidated.

## Explored directions and selection

Three directions were presented during the initial discussion:

| Direction | Status | What remains useful |
| --- | --- | --- |
| The Smallest Hoard: short treasure-puzzle capers | Selected game direction; detailed rules remain a working baseline | Small rooms, clever nonlethal solutions, treasure collection, and visible ship construction. |
| Little Wings, Long Way Home: short arcade escapes | Parked alternative | Expressive gliding and chase gags may inform isolated visual moments, but auto-running and precision movement are not current core mechanics. |
| The Dragon Nobody Ordered: cozy jobs and problem solving | Parked alternative | Warmth, helpful dragon abilities, and friendly “monster” characters can inform the selected game without adding a café, farming, or employment simulator. |

These are working titles from exploration. This research did not establish trademark clearance or final store-name availability. The selected game's current story is owned by [Story and world](story-and-world.md); this table does not define alternate active storylines.

## Engine and animation tools

| Fact checked | Primary source | Application to the plan |
| --- | --- | --- |
| Godot uses the MIT license and permits commercial games; redistribution of the engine requires its copyright/license notice. | [Godot license](https://godotengine.org/license/) | Keep the required notice in eventual credits/license material. Engine licensing does not supply rights to third-party assets. |
| Compatibility is a Godot renderer intended for lower-end hardware and is a sensible option for 2D projects. | [Renderer overview](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html) | It is the initial renderer choice, subject to the actual game's device tests. |
| Godot supports cutout animation, replacement sprite frames, deformation, and coordinated particles and animation properties. | [Cutout animation](https://docs.godotengine.org/en/stable/tutorials/animation/cutout_animation.html), [2D skeletons](https://docs.godotengine.org/en/stable/tutorials/animation/2d_skeletons.html), [Sprite animation](https://docs.godotengine.org/en/stable/tutorials/2d/2d_sprite_animation.html) | The hybrid pipeline is supported, but no production rig has yet demonstrated our desired result. Some tutorial pages are flagged as not fully updated for Godot 4.7; check exact editor steps against the version selected for implementation. |
| Hidden artwork, rounded joint overlaps, relaxed bendable pieces, and separate front/back layers improve animation-ready asset preparation. | [Spine asset-preparation guide](https://esotericsoftware.com/blog/How-to-cut-your-assets-for-animation) | These preparation practices also apply to our native Godot rig. |
| Pose blocking, timing curves, anticipation, and overlapping movement are established animation practices. | [Spine animating workflow](https://esotericsoftware.com/spine-animating), [Animation Mentor's principles guide](https://www.animationmentor.com/blog/tutorial-12-principles-of-animation/) | Smooth interpolation alone does not establish appealing motion. Detailed quality criteria belong to the art document. |
| Spine has an official Godot runtime, including Android export support; the package must match the engine version. Meshes are excluded from Essential. | [Spine Godot integration](https://esotericsoftware.com/spine-godot), [Spine feature tiers](https://esotericsoftware.com/spine-purchase), [Editor license](https://esotericsoftware.com/spine-editor-license) | Spine Professional is a possible later authoring choice, with licensing and integration costs to assess before adoption. No purchase is currently required. |
| Godot supplies 2D lighting, normal/specular maps, and additive-sprite alternatives to lights. Additive sprites do not cast shadows. | [2D lighting and shadows](https://docs.godotengine.org/en/stable/tutorials/2d/2d_lights_and_shadows.html) | Use the restrained lighting plan in the art document first; add authoring and rendering complexity only when demonstrated useful. |
| Godot supports a design resolution with viewport scaling; mobile layouts must accommodate different aspect ratios. | [Multiple resolutions](https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html) | Validate framing and readable character scale before generating production scenery. |
| Mobile GPU performance can differ greatly from desktop; batching, material reuse, texture changes, and pixel cost affect performance. | [GPU optimization](https://docs.godotengine.org/en/stable/tutorials/performance/gpu_optimization.html), [Profiler](https://docs.godotengine.org/en/stable/tutorials/scripting/debug/the_profiler.html) | An Android build is part of the proof, and a schematic or desktop preview is not a performance result. |
| Krita is free/open-source painting software; Audacity is a free audio editor. | [Krita](https://krita.org/en/), [Audacity](https://www.audacityteam.org/) | Both fit the initial toolchain without additional subscriptions. |

The suggested artwork counts, room counts, time estimates, and quality targets in this repository are production judgments. They are not limits promised by the engine or measured results from an existing build.

## Persistence and mobile lifecycle references

| Reference | What it establishes | Boundary |
| --- | --- | --- |
| [Godot data paths](https://docs.godotengine.org/en/stable/tutorials/io/data_paths.html) | `user://` is the writable persistent-data location for a deployed project. | The project's chosen save contents and transaction boundaries are specified in the technical architecture. |
| [Godot saving-games tutorial](https://docs.godotengine.org/en/stable/tutorials/io/saving_games.html) | Provides a serialization reference and examples. | The tutorial does not require saving a snapshot of every object or the dragon's position inside a room. |
| [Handling quit requests](https://docs.godotengine.org/en/stable/tutorials/inputs/handling_quit_requests.html) | Mobile lifecycle behavior cannot be treated as a guaranteed desktop-style quit sequence; a suspended Android app can be killed. | Save required progress at the specified events and do not depend on a final quit callback. Resume behavior is defined in the technical architecture. |

## Music and AI account facts

| Fact checked | Primary source | Application to the plan |
| --- | --- | --- |
| Suno's paid-use guidance includes use in video games. Its terms effective September 3, 2026 tie permitted commercial use to an approved official download under the applicable terms and plan. | [Paid-use guidance](https://help.suno.com/en/articles/9601665), [Suno terms](https://suno.com/terms) | Obtain permitted downloads of chosen original tracks and retain their records. Merely keeping a generated track in an account is not the workflow we will rely on. |
| The current help page lists 20 song downloads per month for Pro, with stems and multiple formats included in that song's download. Allowances reset on the billing date. | [Suno download allowances](https://help.suno.com/en/articles/13926209) | This is a dated quota, not a permanent entitlement. Check the actual account before planning export volume. |
| Suno distinguishes commercial-use permission from guaranteed copyright protection. Its terms also impose restrictions on remixes and on material supplied to the service. | [Paid-use guidance](https://help.suno.com/en/articles/9601665), [Suno terms](https://suno.com/terms) | Keep original-track and input provenance; do not assume every accessible output has the same permitted use. |
| ChatGPT and API billing are separate; eligible subscription benefits can exist and require their own activation and account conditions. | [OpenAI billing guidance](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform), [API-credit benefit guidance](https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions) | “OpenAI Pro” does not establish inspected entitlements or an API balance. The offline game needs no runtime API integration under the current plan. |

The soundtrack specification is in [Audio](audio.md), and operational provenance records are defined in [Tools and workflow](tools-and-workflow.md#asset-provenance-and-license-records). Those documents intentionally refer here for mutable external terms and quotas.

## Android publishing facts

| Fact checked | Primary source | Application to release planning |
| --- | --- | --- |
| Godot's Android export instructions recommend OpenJDK 17 and installation of the Android SDK. Play export uses a signed Android App Bundle. | [Godot Android export](https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_android.html) | Pin the build environment and keep signing material secure. Generic SDK examples in tutorials are not substitutes for current Play policy. |
| Since August 31, 2026, new Android phone apps and updates submitted to Play must target Android 16/API 36 or higher. | [Play target API policy](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en) | Recheck the target at submission time; this dated requirement does not specify the game's minimum supported Android version. |
| Native-code Android apps distributed through Play have 64-bit support obligations. | [Android 64-bit requirements](https://developer.android.com/google/play/requirements/64-bit) | Verify the exported engine and all native dependencies, rather than only the gameplay language. |
| Google's current guide says apps targeting Android 15/API 35 and higher must support 16 KB memory pages on 64-bit devices, and states that unsupported app updates will be blocked starting February 1, 2027. | [16 KB compatibility guide](https://developer.android.com/guide/practices/page-sizes) | Build and test for compatibility from the start. Do not treat this update-block date as an exemption for an incompatible new game. |
| Godot introduced out-of-box 16 KB support in version 4.5. | [Godot 4.5 release](https://godotengine.org/releases/4.5/) | Use appropriate current export templates and check any native plugin; engine support alone does not validate every added library. |
| Personal developer accounts created after November 13, 2023 have a closed-testing requirement of at least 12 continuously opted-in testers for 14 days before applying for production access. | [Play testing requirements](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en) | Confirm account applicability. Finishing the test leads to an application; it does not establish automatic production approval. |

The account's actual type, creation date, verification state, and production-access status have not been inspected. Release requirements may change while this game is developed. The release phase in the production plan must confirm the current applicable obligations.

## Research limits and next evidence

No production images, reusable Godot rig, playable Android prototype, performance measurements, player study, final campaign economy, or market validation has been completed. The HTML animation diagram is educational and uses placeholder shapes; it is not a gameplay implementation or production-quality acceptance test.

The next evidence should come from the camera blockout, animation proof, second-room reuse proof, and playable slice described in [Production plan](production-plan.md). The decision register owns which unresolved choices must be settled as that evidence arrives.
