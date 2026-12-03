# Vision and scope

**Status:** product direction confirmed; the detailed design remains a working baseline. See [Decisions and open questions](decisions-and-open-questions.md) for the status of individual choices.

## Product promise

> Everyone thinks you are hoarding treasure. You are only trying to get home.

The Smallest Hoard follows a good-hearted hatchling that emerges from an egg on Earth. The dragon collects gold to build a ship and return to its family on the dragon planet. The player understands the loving purpose of the hoard even while celebrated fairy-tale heroes interpret it as evidence of a dangerous monster.

The selected direction is a compact, level-based puzzle adventure with treasure capers and gentle conflict. The narrative baseline is specified in [Story and world](story-and-world.md); the playable loop is specified in [Gameplay and progression](gameplay-and-progression.md).

The title is a **working title**. Availability and store-name clearance have not been researched.

## Intended experience

### A dragon whose kindness is playable

The player succeeds through observation, useful abilities, rescue, repair and clever escapes. The story's claim that the dragon is good should agree with what the player repeatedly does. Traditional heroes can be antagonists, while creatures usually called monsters can become allies. Character behavior matters more than a blanket reversal of every human and creature.

### A small journey with a clear destination

Each room has a readable local problem. Completing rooms contributes to a visible long-term goal: a ship that takes shape and ultimately reaches the family. The experience should have a satisfying ending rather than depend on an endless economy.

### Warmth, humor and gentle tension

Guards and hazards can create suspense without requiring lethal attacks or graphic injury. The dragon's reactions, comic reversals and relationships should carry much of the appeal. More elaborate violence and destruction are outside the intended tone.

### A game designed for a phone

Touch interaction, legible clues, readable character poses, interruption handling and actual Android performance are first-class design constraints. Desktop editor previews are development tools; they do not establish that the mobile experience works.

### Deliberate reuse with authored variety

A reusable character and regional scenery kits should support different authored puzzles. New levels primarily require thoughtful layouts and interactions, rather than a new set of full-body animation images or a unique illustration for every screen. Reuse must still leave levels visually understandable and mechanically distinct.

## Audience hypothesis

The initial hypothesis is an approachable game for players who enjoy compact puzzles, expressive characters and warm visual storytelling. The exact target age range, difficulty profile and store audience declarations remain open. A cute protagonist does not by itself establish that the game is specifically directed at children or determine its content rating.

The comparison research establishes relevant formats and thematic overlap, not market demand or likely revenue. See [Research and sources](research-and-sources.md).

## Platform and production boundaries

- **Shipping platform:** Android only. No iOS, desktop or web release is part of the initial scope.
- **Team:** one developer using AI assistance, with optional focused specialist help if a demonstrated bottleneck warrants it.
- **Structure:** self-contained authored levels connected by campaign and ship progress; no open world.
- **Service model:** offline single-player. Local progress and interruption behavior are defined in [Technical architecture](technical-architecture.md#saving-and-resuming).
- **Visual baseline:** illustrated 2D with a constrained camera and reusable animation. The exact camera and asset contract belong to [Art and animation](art-and-animation.md).
- **Technical baseline:** a small Godot application without an online game service. Responsibilities are defined in [Technical architecture](technical-architecture.md), while tools and version selection belong to [Tools and workflow](tools-and-workflow.md).

## Outside the initial scope

The baseline does not include multiplayer, guilds, player-created dungeons, player accounts, cloud saves, backend operations, live events or runtime generative AI. Content is authored during development and bundled with the game.

Free camera rotation, a fully 3D world, fully destructible terrain, a large roster of playable dragons, a full farming/café/crafting simulation and a large RPG combat system would each change the production assumptions. They are not hidden requirements of the selected direction.

Full voice acting, elaborate cinematics and a mandatory hunger or survival system are also outside the starting scope. Exact release content and the proposed purchase model are owned by [Production plan](production-plan.md); they are not commitments in this vision document.

## What must be established before expansion

The project needs evidence that its central interaction is enjoyable, that its dragon is appealing in motion at phone size, and that another room can be built from the same art kit. A good concept image or the existing browser schematic does not establish those results.

The milestone sequence and expansion gates are defined once in [Production plan](production-plan.md). Detailed visual criteria are defined once in [Art and animation](art-and-animation.md).
