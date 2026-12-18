#!/usr/bin/env python3
"""Read the First Coins Markdown tracker without a separate task database."""

import argparse
import re
from pathlib import Path
from typing import NamedTuple


TRACKER = Path(__file__).resolve().parents[1] / "docs" / "poc-tasks.md"
STATES = ("Todo", "Active", "Human", "Blocked", "Done")


class Task(NamedTuple):
    id: str
    state: str
    after: tuple
    work: str
    human: str
    check: str
    phase: str

    def missing(self, tasks):
        return [key for key in self.after if tasks[key].state != "Done"]

    def label(self):
        return f"{self.id}  {self.state:<7} {self.work.split('**')[1]}"


def read_tracker(markdown):
    board, marker, notes = markdown.partition("\n## Handoffs\n")
    if not marker:
        raise ValueError("Missing Handoffs section")
    tasks, latest = {}, {}
    phase = None
    for line in board.splitlines():
        if re.match(r"^## [0-9]+\. ", line):
            phase = line[3:]
        if not phase or not line.startswith("|") or line.startswith(("| ID |", "| ---")):
            continue
        fields = [cell.strip() for cell in line.strip("|").split("|")]
        if len(fields) != 6 or not all(fields):
            raise ValueError(f"Expected six populated cells in {line}")
        key, state, after, work, human, check = fields
        if not re.fullmatch(r"T[0-9]{2,}", key) or key in tasks:
            raise ValueError(f"Invalid or duplicate ID {key}")
        if state not in STATES or not re.match(r"^\*\*[^*]+\*\*", work):
            raise ValueError(f"{key} needs a valid state and bold work title")
        deps = () if after == "—" else tuple(s.strip() for s in after.split(","))
        for dep in deps:
            if dep not in tasks:
                raise ValueError(f"{key} must list an earlier task as prerequisite, got {dep}")
        tasks[key] = Task(key, state, deps, work, human, check, phase)
    if not tasks:
        raise ValueError("No task rows found")
    for match in re.finditer(r"^- (T\d+) (\d{4}-\d{2}-\d{2} — .+)$", notes, re.M):
        key, entry = match.groups()
        if key not in tasks:
            raise ValueError(f"Unknown ID in handoff {key}")
        latest[key] = entry
    for task in tasks.values():
        if task.state in ("Human", "Blocked", "Done") and task.id not in latest:
            raise ValueError(f"{task.id} needs a dated handoff")
        if task.state == "Done" and task.missing(tasks):
            raise ValueError(f"{task.id} marked Done with unfinished prerequisites: "
                             + ", ".join(task.missing(tasks)))
    return tasks, latest


def available(tasks):
    for state in ("Active", "Todo"):
        for task in tasks.values():
            if task.state == state and not task.missing(tasks):
                yield task


def show(task, tasks, latest):
    print(task.phase)
    print(f"{task.id} [{task.state}] {task.work.replace('**', '')}")
    if task.after:
        print("After:", ", ".join(f"{key} ({tasks[key].state})" for key in task.after))
    if task.missing(tasks):
        print("Unfinished prerequisites:", ", ".join(task.missing(tasks)))
    print("Human:", task.human)
    print("Done when:", task.check)
    if task.id in latest:
        print("Last handoff:", latest[task.id])
    print("Read AGENTS.md and the phase links in docs/poc-tasks.md.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", nargs="?", choices=("list", "next", "show", "check"),
                        default="list")
    parser.add_argument("id", nargs="?", help="task number for show, e.g. T01 or 1")
    args = parser.parse_args()
    try:
        tasks, latest = read_tracker(TRACKER.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if args.command == "show":
        match = re.fullmatch(r"[tT]?([0-9]+)", args.id or "")
        key = f"T{int(match[1]):02d}" if match else None
        if key not in tasks:
            parser.error("Use show with an existing task ID. Run without arguments to list tasks.")
        show(tasks[key], tasks, latest)
        return
    if args.id:
        parser.error("Only show takes a task ID")
    ready = list(available(tasks))
    if args.command == "next" and ready:
        show(ready[0], tasks, latest)
        return
    done = sum(task.state == "Done" for task in tasks.values())
    print(f"{done}/{len(tasks)} done. Available:", ", ".join(t.id for t in ready) or "none")
    if args.command == "check":
        print("Tracker structure, prerequisite order and handoff references OK.")
    else:
        for task in tasks.values():
            if args.command == "next" and task.state not in ("Human", "Blocked"):
                continue
            missing = task.missing(tasks)
            print(task.label(), "Waiting on " + ", ".join(missing) if missing else "")
            if task.state in ("Human", "Blocked"):
                print("    " + latest[task.id])


if __name__ == "__main__":
    main()
