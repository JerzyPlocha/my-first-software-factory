# Roadmap

**Goal:** one command runs a factory on the mapper's spec; the result passes all acceptance tests,
with no code edited by me.

**Factory workspace:** `~/dev/vanilla-software-factory`, filled from the tag
`fixed-spec-version-for-the-first-run` (learning/decision-log.md, decision-15).
**Reference:** SSSF @ de31374, recreate with
`git clone https://github.com/disler/super-simple-software-factory reference/sssf && git -C reference/sssf checkout de31374`

## Now

Choose the next step from Later.

## Done

1 · one model call through Pi (2026-11-12) · 2 · SSSF demo (2026-11-14) · 3 · spec as 4 failing tests (2026-11-15) ·
4 · SSSF set up in the workspace (2026-11-15) · 5 · first factory run, `adw_id 62f37260`: plan, build, tests green on
the first try, 5 of 5 phases, 2,378,932 tokens, $0.74, about 5 minutes (2026-11-15) · 6 · goal reached: 4 of 4
scenarios pass (14 tests in total), protected tests untouched, only the factory's commit after the starting point
(2026-11-15)

## Later

7 · same result in 3 of 5 runs · 8 · a local model for one role · 9 · an independent evaluator of the app's output ·
my own factory (learning/curriculum.md, task-2)
