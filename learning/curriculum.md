# Curriculum

A learning path through the nine factory concepts, tied to the roadmap steps.
Exit test (from [CLAUDE.md](CLAUDE.md)): a one-page design note mapping the nine concepts onto Temporal and OpenHands,
approved by the `concept-reviewer` subagent.
Related: [fundamental-concepts.md](fundamental-concepts.md) · roadmap: [my-factory/docs/ROADMAP.md](../my-factory/docs/ROADMAP.md)

| Id | Roadmap step | You learn | Concepts | Status |
|---|---|---|---|---|
| module-1 | step 1: ask a remote model through Pi | what a single model call is; tokens and cost | concept-8 agent-composition | done |
| module-2 | step 2: run SSSF's demo | a factory run end to end; envelopes; the run record | concept-1 code-owns-the-loop, concept-4 typed-handover, concept-9 record-while-running | done |
| module-3 | step 3: the spec as failing tests | fixtures, scenarios, property-based tests | concept-3 failed-by-default | next |
| module-4 | step 4: the factory's plan step | copying and adapting SSSF code with a record in `copied-from-reference.md` | concept-1 code-owns-the-loop, concept-4 typed-handover | |
| module-5 | step 5: build, test, retry | running known commands as code; checking claims; corrections in the same session; write boundaries | concept-2 known-commands-are-code, concept-5 verify-claims, concept-6 correct-in-same-session, concept-7 enforced-boundaries | |
| module-6 | step 6: goal reached | factory metrics; no human edits | all | |
| module-7 | step 7: 3 of 5 runs | repeatable runs, one workspace per run | concept-9 record-while-running | |
| module-8 | step 8: a local model for one role | choosing models per role | concept-8 agent-composition | |
| module-9 | step 9: independent evaluator | judging output quality without gaming | concept-3 failed-by-default, concept-5 verify-claims | |

## How to study each module

1. Recall from scratch: explain the module's concepts on a blank page before reading anything.
2. Do the roadmap step; read the code it touches (for SSSF, start with the script and its envelope).
3. Answer the matching [self-check-questions.md](self-check-questions.md); add one question of your own.
4. Record what changed in [decision-log.md](decision-log.md) and anything new in [lessons-learned.md](lessons-learned.md).

## Tasks for later

- task-1 · Draw the software factory as a concept map in draw.io (spec → factory loop → agent → application → tests → run record → metrics) and score it with the mapper once the mapper exists.
