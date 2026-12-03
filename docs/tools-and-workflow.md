# Tools and workflow

This document owns the production toolchain, asset provenance records, and day-to-day workflow. The tools below form a **working baseline**; no Godot project, production rig, or Android build exists yet. Confirmed product decisions and unresolved choices are tracked in [Decisions and open questions](decisions-and-open-questions.md).

Dated licensing, platform requirements, and supporting links live in [Research and sources](research-and-sources.md). The visual specification belongs to [Art and animation](art-and-animation.md), the sound specification to [Audio](audio.md), and implementation responsibilities to [Technical architecture](technical-architecture.md).

## Available accounts and production constraints

The developer has reported access to Suno Pro, a Google developer account, and an “OpenAI Pro” account. Account type, plan entitlements, API balances, and Play production-access status have not been inspected. This plan does not require purchasing another subscription for the prototype.

The team is one developer assisted by AI. Tools should preserve editable sources and make revision practical. AI-generated output enters the same review process as other work; generation alone does not establish visual consistency, animation readiness, correctness, or permission to ship an asset.

The initial game is offline single-player. AI assists development and content production; it is not a service called by the running game. Player accounts, a backend, cloud saves, and runtime model integration are outside the current baseline. A future online feature would require an explicit design and operating-cost decision.

## Toolchain

| Work | Working choice | Use and boundary |
| --- | --- | --- |
| Engine and gameplay | Current stable Godot, standard build, with GDScript | Build scenes, puzzle rules, presentation, input, and persistence. Pin a specific version when implementation begins. |
| Renderer | Godot Compatibility | Starting point for the illustrated 2D game and broad Android hardware support. Measure the actual scene before changing renderers or adding expensive effects. |
| Android build tools | Android SDK installed through Android Studio; OpenJDK 17 | Export and test on Android. Select SDK/build-tool versions that satisfy the release policy recorded at build time. |
| Concepts and development assistance | Available AI image and coding tools | Explore designs, draft code and dialogue, and assist debugging. Review generated work against the canonical design and working build. |
| Source artwork | Krita | Maintain layered masters, repair hidden joint areas, clean edges, and export transparent pieces. |
| Character animation and effects | Godot's native animation tools | First choice for the hybrid animation pipeline specified in the art document. |
| Music creation | Suno Pro | Create candidate original music and obtain permitted official downloads. Follow the audio brief and retain provenance records. |
| Audio editing | Audacity | Edit and audition music loops, sound levels, transitions, and sound effects. |
| Version control | Git | Track design documents, code, configuration, and an intentional source/export asset policy. Decide on large-file storage when actual binary sizes are known. |

Spine Professional is an optional future animation-authoring tool if the native workflow becomes a demonstrated bottleneck. Its official Godot runtime supports Android; version compatibility and licensing must be checked before adoption. Mesh deformation is not included in Spine Essential. Buying a different editor would not remove the need for prepared artwork and animation direction. The supporting facts are recorded in [Research and sources](research-and-sources.md#engine-and-animation-tools).

## Reproducible project setup

When implementation starts, record the selected Godot version, matching export-template version, renderer, JDK version, Android SDK packages, and any plugins in the repository. “Current stable” is a selection rule for this planning stage, not a reproducible build specification.

Start without native plugins unless a concrete requirement justifies one. Each addition creates another compatibility and release check. Export templates and plugins must match the chosen engine version; an editor preview does not demonstrate that an Android export works.

Create an early device build before investing in the full asset library. Use a representative Android phone throughout development, with additional hardware and screen-shape testing as the game approaches release. Device testing and release obligations are organized in [Production plan](production-plan.md).

Signing keys, passwords, API keys, and private account records must not be committed to the repository. Keep signing material backed up in owner-controlled storage. The offline prototype does not need a runtime API key.

## Content production workflow

1. Read the relevant canonical brief and identify the asset's purpose, viewpoint, display size, and required states.
2. Produce a small candidate set or draft, using an established reference rather than inventing a new style for each asset.
3. Prepare the editable source and runtime exports. Keep their relationship traceable.
4. Integrate the asset into the game at its real display size, with the surrounding scenery, motion, and effects.
5. Review the result against the applicable acceptance criteria, revise it, and record its shipping status.

For artwork, the source-to-export procedure and quality criteria are owned by [Art and animation](art-and-animation.md). A generated illustration or sprite sheet is a draft until that process demonstrates that it works in motion. For sound, looping, cue placement, and mix requirements are owned by [Audio](audio.md).

Do not generate an entire region before the animation and reuse gates pass. Keep the approved reference drawing and source files stable while building the first rig. A change to proportions, perspective, or joint layout can require updates to exports and animations; a change to the camera can affect the entire art plan.

AI-assisted code should be changed in small reviewable steps and exercised in the real project. Keep puzzle rules testable separately from animation timing as specified in the technical architecture. Use verification appropriate to the change; the documentation itself is not evidence that a system has been implemented or tested.

## Asset provenance and license records

Maintain a lightweight asset manifest when actual assets are created or acquired. One entry should connect the editable master, runtime exports, origin, permitted use, and review status. An image-generation history is useful provenance, but it does not replace checking applicable terms or input rights.

The following is a schema example only. It does not describe existing files or grant a license:

```json
{
  "id": "<stable-asset-id>",
  "kind": "<character|scenery|effect|music|sound|ui>",
  "source_file": "<path-to-editable-master>",
  "runtime_files": ["<path-to-runtime-export>"],
  "creator_or_tool": "<actual-creator-or-tool>",
  "source_reference": "<source-url-or-creation-record>",
  "acquired_at": "<YYYY-MM-DD>",
  "license_or_terms_reference": "<actual-terms-and-version-or-date>",
  "download_record_reference": "<record-if-applicable>",
  "usage_status": "pending_review",
  "review_notes": "<actual-review-result>"
}
```

For Suno music, retain the original track reference and evidence of the permitted download under the applicable paid plan. Current licensing facts are centralized in [Research and sources](research-and-sources.md#music-and-ai-account-facts); do not rely on the older shorthand that any song merely created during a paid subscription is automatically ready to ship. For third-party assets, record the actual license and any attribution obligations. Godot's own required notice also belongs in the eventual game credits/license material.

Keep private receipts and account evidence outside public source control when they contain personal or financial information. The manifest can refer to a private record without including its contents.

## Changing the workflow

An optional tool becomes part of the production stack only after a real need, an export test, and a recorded decision. Update the canonical document for the affected subject and the decision register together. Preserve editable masters and verify downstream exports after tool or engine upgrades.
