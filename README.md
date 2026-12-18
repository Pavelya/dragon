# The Smallest Hoard

Design and production documentation for an Android puzzle adventure made by one developer with AI assistance.

**Repository status:** pre-production. The game has not been implemented. There is no Godot project, playable build, production character rig, or approved art library yet. The existing animation schematic is an educational example, not a game prototype.

## Start here

Open the **[First Coins task tracker](docs/poc-tasks.md)** to see every POC task, who does what and how to verify it. In this repository, ask an agent to **“Work on task T01”** or **“Work on the next task”**. The [agent instructions](AGENTS.md) explain how to load context and leave a handoff. To check the queue yourself, run `python3 tools/tasks.py next`.

1. Read [Vision and scope](docs/vision-and-scope.md) for the product promise and boundaries.
2. Read [Decisions and open questions](docs/decisions-and-open-questions.md) to distinguish confirmed direction from the working design and unresolved choices.
3. Use the subject documents below when designing or implementing that part of the game.
4. Follow [Production plan](docs/production-plan.md) for the next milestone and the conditions for expanding production.

The next connected-playable target is the [three-level POC](docs/production-plan.md#three-level-poc-scope). Its scope is distinct from the optional later polished slice and the full campaign.

## Documentation map

Each subject has one authoritative document. Other documents link to that owner rather than redefine its rules.

| Document | Owns |
| --- | --- |
| [Vision and scope](docs/vision-and-scope.md) | Pitch, intended experience, audience hypothesis, product boundaries |
| [Story and world](docs/story-and-world.md) | Narrative baseline, characters, gold's story purpose, story progression and ending |
| [Gameplay and progression](docs/gameplay-and-progression.md) | Player loop, controls, interaction vocabulary, nonlethal conflict, economy and progression |
| [Level-authoring playbook](docs/level-authoring-playbook.md) | Shared terminology and units, reusable level template, event/beat authoring, boss phases and authoring review |
| [POC rules profile](docs/poc-rules-profile.md) | Versioned provisional action costs, guard timing, resolution order and POC reward tuning |
| [Bakery Caper level script](docs/levels/level_bakery_01.md) | First room's complete layout, states, dialogue, cues, asset requests and verification record |
| [Technical architecture](docs/technical-architecture.md) | Runtime responsibilities, state flow, content structure, local saving and Android lifecycle |
| [Art and animation](docs/art-and-animation.md) | Camera, visual language, asset preparation and budgets, animation, layers, lighting and visual acceptance criteria |
| [Audio](docs/audio.md) | Musical direction, sound cues, looping, synchronization and sound-off readability |
| [Tools and workflow](docs/tools-and-workflow.md) | Tool responsibilities, AI-assisted production, asset provenance and working practices |
| [Production plan](docs/production-plan.md) | Milestones, scope estimates, dependencies, playtesting and release preparation |
| [First Coins task tracker](docs/poc-tasks.md) | POC execution order, AI and human responsibilities, task status and evidence |
| [Decisions and open questions](docs/decisions-and-open-questions.md) | Decision status, unresolved choices and change control |
| [Research and sources](docs/research-and-sources.md) | Comparable games, parked alternatives, dated external facts and primary-source links |

## Existing supporting material

[Animation assembly schematic](output/dragon-animation-anatomy.html) demonstrates movable parts and a short puff using placeholder shapes. It is an inline visualization fragment designed for the Codex conversation host; it is not a standalone web page, a Godot scene, final artwork, or proof of Android performance. Its role and limitations are documented in [Art and animation](docs/art-and-animation.md).

[Bakery specification verifier](tools/verify_bakery_spec.py) is an independent, manually matched finite-state model. Run `python3 tools/verify_bakery_spec.py` from the repository root to reproduce its abstract rule checks. It is not a game implementation, Markdown loader, filesystem-save test or evidence of Android/animation quality. The level script records its scope and results.

## Keeping these documents coherent

- Change a rule in its owning document, then update the decision register and any affected references in the same change.
- Use the status definitions in [Decisions and open questions](docs/decisions-and-open-questions.md#status-definitions). Do not describe a proposed design or estimated scope as implemented or validated.
- Keep numerical tuning, asset counts, production estimates and external policy facts in their owning documents. Summaries and links may refer to them; competing specifications should not be added elsewhere.
- Resolve an open question explicitly before depending on its answer. A prototype may test an alternative without silently changing the baseline.
- External tooling and publishing details are dated research. Recheck the relevant source before purchasing a tool, exporting a release or publishing on Google Play.
- Keep documentation links repository-relative. Keep generated builds, machine-specific paths, credentials and signing secrets out of the documentation.

The initial documentation baseline records the discussion through **2026-12-02**. The level-authoring playbook, bounded POC scope, provisional rules profile and first complete level script were added on **2026-12-03**.
