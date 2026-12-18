# The Smallest Hoard

## Running a POC task

Treat “work on task T03”, “work on task 3” and “resume T03” as requests to execute that task, including verification and tracking. “Work on the next task” selects one available task. No conversation history is required.

1. From the repository root run `python3 tools/tasks.py show T03` with the requested ID, or `python3 tools/tasks.py next`. Read the matching row, its phase introduction and relevant handoffs in [the tracker](docs/poc-tasks.md). The Markdown is authoritative and also works without Python. If asked for status only, report it without changing files.
2. Read [POC scope and pass criteria](docs/production-plan.md#three-level-poc-scope), the relevant [decisions](docs/decisions-and-open-questions.md), the linked specifications for this task and the actual files and tests it touches. Check `git status --short` and preserve unrelated work. Look up missing context in the [README map](README.md#documentation-map) and completed prerequisites before asking the user.
3. Respect **After**. For a requested task with missing prerequisites, name the unfinished IDs and recommend the first actionable prerequisite. Do not silently substitute another task. For **Done**, report the evidence unless asked to revisit it. For **Human** or **Blocked**, check whether new evidence or access resolves the handoff before resuming. For an unknown ID, say so and suggest a valid next task.
4. Mark the row **Active** and implement the requested scope. Reuse existing work. Record provisional choices as such. If a design rule changes, follow the [change process](docs/decisions-and-open-questions.md#change-control) and recheck affected traces. Keep the README and any affected implementation-status claims accurate when introducing the first project, build, assets or tests.
5. Run the row's checks and relevant regression tests. Use `python3 tools/verify_bakery_spec.py` for Bakery rule changes alongside actual engine tests when available. Model results cannot certify a device, artwork, player reaction or a successful disk write.
6. Update the row and append a dated [handoff](docs/poc-tasks.md#handoffs) with paths, checks, outcomes and remaining work. Run `python3 tools/tasks.py check` and `git diff --check`. Report the task ID, status, verification and next action. Stop after the requested task unless the user requested more.

## Human involvement

Do all available preparation, implementation and testing. Where a human check is outstanding, give the exact build or file, short steps and what to report. Use **Human** until real observations or a decision arrive. Record the user's reply and finish any follow-up checks on resume. A failed gate needs revision and retesting before it passes. Never invent approvals, device results, playtime, player feedback or license evidence.

For “What do you need from me?”, run `python3 tools/tasks.py` and summarize current Human handoffs and any Blocked items requiring the user. Distinguish upcoming checks from action needed today. If reopening a completed prerequisite, move dependent Done tasks back to Todo for revalidation, preserving their earlier evidence.

Use the free toolchain and the reported ChatGPT Plus and Suno Pro plans. Keep the game offline. Do not assume API credits or access to private accounts. Keep secrets, receipts, identifying player data, generated builds and local paths out of the repo. Publishing, paid services and the five-level expansion are outside these tasks.
