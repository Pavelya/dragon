# Art and animation

Status: **working baseline, pending the visual proof described below**. This document specifies a proposed production method; it does not describe an implemented Godot project or approved final artwork.

This is the source of truth for camera composition, visual assets, animation, lighting, and visual acceptance criteria. [Gameplay and progression](gameplay-and-progression.md) owns the rules those visuals represent. [Audio](audio.md) owns sound and music. [Tools and workflow](tools-and-workflow.md) owns tool selection, asset records, and licensing. Project-wide decision status is recorded in [Decisions and open questions](decisions-and-open-questions.md).

## Visual goals

The proposed style is an illustrated storybook with soft shading, readable shapes, and an expressive hatchling. The dragon should feel small, curious, and kind. Its movement and reactions should carry that personality during ordinary play, rather than relying on expensive cinematics.

Priorities are:

- Clear character silhouettes and puzzle objects at actual phone size.
- Consistent proportions, palette, outlines, and surface detail across generated and edited art.
- Convincing weight and contact with the environment.
- Gentle effects: smoke rings, warm glows, construction sparkles, and soft landings.
- A manageable set of reusable assets for one developer with AI assistance.

Fine detail that disappears on a phone is a low priority. Animation quality depends on preparation, posing, and timing; generating more illustrations does not by itself establish a usable animation pipeline.

## Camera, movement, and composition

### Proposed view

Start with a fixed, side-on room, like an illustrated dollhouse cross-section. The dragon is viewed from the side and moves left and right along walkable surfaces. Any vertical route must be designed as an explicit movement or interaction; a new climbing or flying action is additional animation work, not an automatic consequence of the rig.

One side-facing rig can be reused and mirrored for the opposite direction. This does not produce convincing front or back views. Top-down movement, an isometric presentation, camera orbiting, or large perspective changes require a revised character-art plan before production assets are made.

### Orientation and framing

Portrait is the initial candidate for compact, touch-friendly rooms. Compare portrait and landscape using gray-block layouts before committing to production art. Choose one orientation for the initial game. Reject a composition that makes the dragon's face, a guard, a route, or an exit too small to read.

Keep the complete puzzle visible at normal gameplay framing. Do not rely on camera motion to reveal a critical hazard or solution. Modest entrance or finale camera moves can be considered later, without changing the gameplay view.

Use a central safe play area for all essential routes, objects, and clues. Accommodate differing Android aspect ratios with decorative margins and an anchored interface, rather than stretching artwork or cropping puzzle information. Keep touch targets and interface controls away from screen cutouts and system interaction areas.

Choose artwork resolution from its actual display size and the maximum intended zoom. A small prop does not need a separate 4K image. Judge the scene on a phone at normal size, not only enlarged in an art editor.

## Asset units and reuse

An **artwork piece** is a unique drawing or texture region. A **placement** is an instance of an existing asset in a room. Several artwork pieces may come from one layered master and may eventually share a texture atlas. These counts are not image-generation quotas, exported-file counts, or draw-call budgets.

The following are planning estimates for a reusable library after the proof succeeds:

| Asset group | Initial reusable artwork | Reuse boundary |
| --- | --- | --- |
| Dragon | Approximately 12–20 body parts and 4–6 eye/mouth expression drawings | Shared throughout the game; equipment can add attachments |
| Guard | Approximately 10–16 parts per guard type | Reuse that type across rooms; a distinct character may need new art and animation |
| Architecture | Approximately 15–25 floor, wall, arch, ledge, and trim pieces | Shared within a visual region |
| Props | Approximately 8–12 prop types, with separate movable parts where needed | Shared across compatible puzzles and rooms |
| Backdrops | Approximately 1–2 variants per region | Reused behind different room compositions |
| Effects | Approximately 4–6 small texture motifs, supplemented by particles and simple shapes | Shared across rooms |

A room may use roughly 20–40 placements of existing scenery pieces and two to four interactive prop types. A later room in the same region may need zero to three new visual elements, together with a new layout and puzzle logic. A new biome, mechanism, enemy type, or special story room can require substantially more artwork.

Reuse should support different layouts, routes, object combinations, and dressing. It is not a plan to repeat an unchanged room. The cost of new art follows new visual themes and interactions more closely than the number of levels.

## Production pipeline

### 1. Establish one character reference

Explore a small number of concepts, then establish one reference for the dragon's proportions, colors, viewing angle, outlines, and shading. Check the silhouette at gameplay size before spending effort on detail. Expressions and any later equipment must follow this reference.

Image generation is useful for exploration and controlled variations. A generated sprite sheet or finished illustration is a draft until its consistency and movement requirements have been checked.

### 2. Prepare a layered master in Krita

Prepare the approved design as a layered source drawing and export transparent image pieces. This includes deliberate drawing and cleanup, not only cutting the visible shapes out of a flattened illustration.

- Draw the hidden portions of limbs, neck, wings, and tail segments. A rotating shoulder must reveal shoulder artwork, not a gap.
- Use rounded overlapping joint ends so the pieces stay connected through their intended range of movement.
- Separate near and far limbs and any elements that must appear both behind and in front of the body.
- Prepare bendable pieces in relaxed shapes that can be adjusted without extreme distortion.
- Keep consistent scale, alignment, and attachment locations across exports.
- Clean transparent edges and test them against both light and dark scene colors.
- Preserve the layered source so a proportion or color correction can be applied coherently.

### 3. Assemble the character in Godot

Build a reusable character scene from the pieces, set joint pivots, and establish their parent relationships and draw order. Begin with straightforward joint transforms. Add a skeleton and flexible mesh deformation where they solve a visible problem, such as a wing or tail that otherwise bends poorly.

Keep movement and interaction rules separate from the visual rig. A visual squash or a wing flourish must not accidentally change the puzzle's movement result. Equipment attaches to defined locations on the same rig and must be checked through all relevant poses.

Define attachment markers for effects and interactions. Breath originates from a marker at the mouth, so it follows the head automatically. This avoids manually aligning a new effect for each room.

### 4. Author and revise animation

Create clear major poses, then tune the timing and movement between them. The animation stores positions, rotations, scales, expression choices, and related timing; it does not require a freshly generated full-body drawing for every displayed frame.

Use a hybrid method:

- Reposition and rotate reusable parts for most movement.
- Use a small number of replacement drawings for expressions and poses that the rig cannot express convincingly.
- Use mesh deformation selectively for flexible parts.
- Use separate particles, small flipbooks, or simple shapes for smoke, sparkles, and other effects.

Native Godot animation tools are the first implementation candidate. A specialized editor such as Spine Professional is an optional workflow change described in [Tools and workflow](tools-and-workflow.md), rather than a prerequisite for this specification.

## Animation behavior and quality

### First three actions

The proof uses only:

| Action | What it must demonstrate |
| --- | --- |
| Idle | A readable resting pose and restrained life, without constant distracting motion |
| Walk, including starts and stops | Consistent travel speed, planted feet, convincing ground contact, and a clean return to idle |
| Puff and recovery | Preparation, a clear main action, correctly attached breath, and an appealing settle |

After the proof, expand toward six to eight reusable actions as the gameplay requires: interacting, a startled reaction, celebrating, and any specifically needed movement are candidates. Do not create climbing, gliding, or cinematic turns merely to fill a list. Animation sets are shared across levels.

### Acting and timing

A puff should read as a small performance: the dragon looks toward its target, prepares its body, moves its head and changes its mouth shape as the breath appears, then settles. The wings and tail can finish after the body. The movement must remain short and responsive enough for repeated puzzle actions.

Avoid moving every part at the same speed and starting or stopping all of them together. Use clear silhouettes, anticipation, appropriate acceleration and deceleration, and delayed follow-through. A little eye movement toward a coin can communicate curiosity without requiring another full-body illustration.

Match the walking cycle to actual travel across a visible floor. A planted foot should stay planted while the body moves past it. Check this during starts, stops, and direction changes, not only while the cycle loops in place.

Transitions matter as much as isolated clips. Test idle to walk, walk to stop, idle to puff, and puff back to idle. The rig must not snap, pop in draw order, or retain an unintended pose from the previous action. Mirrored movement must preserve the same apparent weight and equipment fit.

## Static and dynamic room assembly

Build reusable room objects instead of generating a complete finished screenshot for every level. Proposed visual order is:

1. Distant scenery and background walls.
2. Floors, platforms, and structural pieces.
3. World props, characters, and their contact shadows, with local ordering as needed.
4. Foreground trims and doorway frames.
5. Effects, ordered or masked appropriately for their location.
6. Screen-fixed interface elements.

Collision, movement, and interaction shapes are defined separately from the artwork. The technical separation is specified in [Technical architecture](technical-architecture.md).

| Element | Visual preparation | Proposed movement |
| --- | --- | --- |
| Walls and floors | Reusable static pieces | Usually none |
| Door | Background opening, separate door leaf, and foreground frame | Move or rotate the door leaf while preserving occlusion |
| Chest | Separate base and lid; interior art if visible | Animate the lid; emit reward effects from an attachment point |
| Furnace | Static structure with a separate flame and glow | Small flame loop and changing light/glow state |
| Lever | Separate base and handle | Rotate the handle to communicate its state |
| Banner or curtain | Separate from the wall | Restrained joint or mesh movement if it improves the scene |
| Smoke, sparkles, and gold trails | Small reusable textures or shapes | Particle or short effect animation |

Artwork behind moving objects must exist. Do not paint a door, chest lid, changing flame, glow, or changing cast shadow permanently into a background. Foreground decoration must not hide critical puzzle information or touch targets.

Most architecture can stay still. A few recurring ambient movements are sufficient to make a room feel alive; moving every object competes with the player's attention.

## Lighting and rendering

Start with soft painted ambient shading, a consistent palette, a simple ground-contact shadow beneath actors, and localized glow for a furnace or breath. Use soft, neutral, top-biased shading on the dragon so mirroring it does not reverse a conspicuous painted light source.

Keep changing light effects separate from permanent artwork. The character, its contact shadow, and the room should agree about where the ground is and what is illuminated.

Real-time 2D lights and shadows are available in Godot but are not required throughout the initial scene. A restrained additive glow is a candidate for brief effects; it brightens the image without providing a true shadow-casting light. Normal maps can add surface response to lighting, but introduce extra textures and preparation. Defer them until the simpler scene demonstrates a need.

Reuse textures and materials where practical. Avoid stacks of large transparent fog, glow, and particle layers. Assess image size, transparent-edge quality, and frame pacing on actual Android hardware. There is no universal safe number of assets that guarantees mobile performance; the implementation must be profiled.

## Visual proof and acceptance gate

This section owns the visual acceptance criteria. [Production plan](production-plan.md) owns when the gate occurs and how it relates to later milestones.

### Scope

Create one 20–30 second in-engine sequence with one prepared dragon, approximately six to ten scenery pieces, and two interactive objects. Show the dragon walking in both directions, stopping, puffing at a furnace, opening a chest, collecting gold, and returning to idle. Include a foreground element that tests passing behind scenery.

This is a deliberately smaller kit than the estimated regional library. Evaluate it running on an Android phone at normal gameplay size.

### Single-scene pass criteria

- The silhouette, expressions, important objects, and action outcomes remain readable at phone size.
- Joints stay connected through the intended movement range, without gaps, stretched features, or obvious disconnected outlines.
- Feet, travel, and contact shadows establish consistent ground contact during starts, travel, stops, and direction changes.
- The puff has clear preparation, an attached emission point, and convincing recovery with appropriate follow-through.
- State transitions and draw order do not snap or pop.
- Mirroring, lighting, equipment attachments if present, and transparent edges remain consistent in the complete scene.
- Essential routes, clues, and interface elements remain visible across the supported screen shapes.
- Frame pacing and the cost of effects are acceptable on representative Android hardware; the target device range remains a project decision until measured.

### Reuse pass criterion

After the single-scene proof passes, assemble a second room from the same kit without requiring a replacement dragon or a new full-scene illustration. This completes the reuse portion of the visual gate. It is the separate next phase in the production plan, not a prerequisite for finishing the first-scene phase.

If the scene fails, revise the reference design, part preparation, rig, timing, composition, or lighting while the library is still small. A focused contribution from an animator on the first rig and three clips is an option if that is the bottleneck. Do not begin batch production merely because a still image looks attractive.

## Existing educational schematic

The repository includes [the animation assembly schematic](../output/dragon-animation-anatomy.html). It shows placeholder parts, their assembly, and a one-shot puff with staggered movement. It is an HTML fragment designed for the conversation's visualization host; opening it directly in an ordinary browser may not supply the expected styles or host behavior.

The schematic is not final character art, a Godot scene, an Android build, a performance test, or evidence that the production art pipeline has passed the acceptance gate. Preserve it as explanatory reference material.

## Research and decision tracking

The primary-source references supporting this approach are collected in [Research and sources](research-and-sources.md). Camera orientation, the final character design, added animation actions, and any advanced-lighting investment must be resolved through [Decisions and open questions](decisions-and-open-questions.md) and the proof, rather than inferred from the estimates in this document.
