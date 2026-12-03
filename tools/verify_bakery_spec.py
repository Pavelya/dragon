#!/usr/bin/env python3
"""Independent, manual formalization of the Bakery Caper specification.

Models docs/levels/level_bakery_01.md and docs/poc-rules-profile.md.
It does not parse Markdown, run Godot, test real persistence, or validate art,
camera placement, input, animation, audio, or Android lifecycle behavior.
Keep its constants and transitions in sync deliberately when the docs change.
"""

from collections import defaultdict, deque
from dataclasses import dataclass
from enum import Enum


NODES = "ABCDEFG"
OVEN, CHEST, RETURN = 3, 6, 0
WATCHED = frozenset((5, 6))
LURE_ACTIONS = 8
REWARD_ID = "level_bakery_01.main_reward"
FIRST_CLEAR_GOLD = 10


class Status(Enum):
    PLANNING = "planning"
    CAUGHT = "caught"
    SUCCESS = "success"


@dataclass(frozen=True)
class State:
    position: int = RETURN
    remaining: int = 0
    carrying_chest: bool = False

    @property
    def guard_anchor(self):
        return "guard_oven" if self.remaining else "guard_post"


@dataclass(frozen=True)
class Result:
    state: State
    status: Status = Status.PLANNING
    valid: bool = True


def outcome_priority(captured, completed):
    """The shared order resolves capture before a candidate completion."""
    if captured:
        return Status.CAUGHT
    return Status.SUCCESS if completed else Status.PLANNING


def step(state, action):
    """One intent; invalid intents cost zero actions and leave state intact."""
    position, carrying = state.position, state.carrying_chest
    refreshed = completed = False
    if action.startswith("move:"):
        target = action.removeprefix("move:")
        if target not in tuple(NODES) or abs(NODES.index(target) - position) != 1:
            return Result(state, valid=False)
        position = NODES.index(target)
    elif action == "warm" and position == OVEN:
        refreshed = True
    elif action == "recover" and position == CHEST and not carrying:
        carrying = True
    elif action == "return" and position == RETURN and carrying:
        carrying, completed = False, True
    elif action != "wait":
        return Result(state, valid=False)

    # Apply player effect, tick existing lure, return guard, capture, success.
    remaining = LURE_ACTIONS if refreshed else max(0, state.remaining - 1)
    after = State(position, remaining, carrying)
    captured = remaining == 0 and position in WATCHED
    return Result(after, outcome_priority(captured, completed))


INTENTS = tuple(f"move:{node}" for node in NODES) + (
    "wait", "warm", "recover", "return", "unknown",
)


@dataclass(frozen=True)
class Progress:
    banked_gold: int = 0
    claimed_rewards: frozenset = frozenset()


def conceptual_commit(progress, result):
    """Pure reward eligibility model; no file I/O or transaction guarantee."""
    if result.status is not Status.SUCCESS or REWARD_ID in progress.claimed_rewards:
        return progress, 0
    return Progress(
        progress.banked_gold + FIRST_CLEAR_GOLD,
        progress.claimed_rewards | {REWARD_ID},
    ), FIRST_CLEAR_GOLD


def check_edges():
    # Leaving the watched zone exactly as the lure expires is safe.
    assert step(State(5, 1, True), "move:E") == Result(State(4, 0, True))
    caught = step(State(5, 1, True), "wait")
    assert caught.status is Status.CAUGHT and caught.state.remaining == 0
    assert caught.state.guard_anchor == "guard_post"
    assert outcome_priority(True, True) is Status.CAUGHT

    for timer in range(LURE_ACTIONS + 1):
        heated = step(State(OVEN, timer), "warm")
        assert heated == Result(State(OVEN, LURE_ACTIONS))
        assert heated.state.guard_anchor == "guard_oven"
    invalid_cases = (
        (State(RETURN, 3), "return"),
        (State(RETURN, 3), "move:D"),
        (State(RETURN, 3), "move:A"),
        (State(RETURN, 3), "warm"),
        (State(CHEST, 3, True), "recover"),
        (State(OVEN, 3), "unknown"),
    )
    for state, action in invalid_cases:
        assert step(state, action) == Result(state, valid=False)

    # Two waits are affordable on the shortest chest run, three are not.
    for waits, expected in ((2, Status.PLANNING), (3, Status.CAUGHT)):
        result = step(State(OVEN), "warm")
        sequence = ("move:E", "move:F", "move:G", "recover")
        sequence += ("wait",) * waits + ("move:F", "move:E")
        for action in sequence:
            result = step(result.state, action)
            if result.status is Status.CAUGHT:
                break
        assert result.status is expected
        if expected is Status.PLANNING:
            assert result.state == State(4, 0, True)

    progress = Progress()
    assert conceptual_commit(progress, caught) == (progress, 0)
    assert conceptual_commit(progress, Result(State(OVEN, 8))) == (progress, 0)
    success = step(State(RETURN, 0, True), "return")
    once, reward = conceptual_commit(progress, success)
    assert reward == 10 and once.banked_gold == 10
    assert conceptual_commit(once, success) == (once, 0)  # Double submission.
    replay_success = step(State(RETURN, 4, True), "return")
    assert conceptual_commit(once, replay_success) == (once, 0)
    # Retry uses the initial attempt state; campaign progress stays separate.
    assert State() == State(RETURN, 0, False)


def analyze():
    initial = State()
    queue = deque([initial])
    previous = {initial: None}
    reverse = defaultdict(set)
    success_sources = set()
    first_success = None
    while queue:
        current = queue.popleft()
        for action in INTENTS:
            result = step(current, action)
            if not result.valid:
                assert result.state == current and result.status is Status.PLANNING
                continue
            if result.status is Status.SUCCESS:
                success_sources.add(current)
                if first_success is None:
                    first_success = (current, action, result)
            elif result.status is Status.PLANNING:
                reverse[result.state].add(current)
                if result.state not in previous:
                    previous[result.state] = (current, action, result)
                    queue.append(result.state)

    can_finish = set(success_sources)
    queue = deque(success_sources)
    while queue:
        for predecessor in reverse[queue.popleft()]:
            if predecessor not in can_finish:
                can_finish.add(predecessor)
                queue.append(predecessor)
    doomed = set(previous) - can_finish
    assert len(previous) == 98
    assert doomed == {State(CHEST, 1, False), State(CHEST, 1, True)}
    for state in doomed:
        assert all(
            result.status is Status.CAUGHT
            for result in (step(state, action) for action in INTENTS)
            if result.valid
        )

    assert first_success is not None
    current, action, result = first_success
    trace = [(action, result)]
    while previous[current] is not None:
        predecessor, action, result = previous[current]
        trace.append((action, result))
        current = predecessor
    trace.reverse()
    assert len(trace) == 15
    return len(previous), len(can_finish), doomed, trace


def main():
    check_edges()
    count, recoverable, doomed, trace = analyze()
    print("Independent specification model; no Markdown parser or Godot runtime.")
    print(f"Reachable nonterminal states: {count}")
    print(f"Can finish without retry: {recoverable}")
    print(f"Missed-deadline states: {len(doomed)} (G, remaining=1, with/without chest)")
    print(f"Shortest successful sequence: {len(trace)} valid actions")
    for number, (action, result) in enumerate(trace, 1):
        state = result.state
        print(
            f"{number:2}. {action:7} -> {NODES[state.position]} "
            f"remaining={state.remaining} chest={int(state.carrying_chest)} "
            f"guard={state.guard_anchor} {result.status.value}"
        )
    print("Passed: expiry boundaries, invalid intents, refresh, capture priority,")
    print("two-wait margin, first-clear gold, replay and duplicate-commit checks.")
    print("Not verified: real save writes, Android lifecycle, input, art or runtime.")


if __name__ == "__main__":
    main()
