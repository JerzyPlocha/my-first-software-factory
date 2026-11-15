# Curriculum

A learning path through the nine software factory principles, tied to the roadmap steps.
Exit test (from [CLAUDE.md](CLAUDE.md)): a one-page design note mapping the nine software factory principles onto Temporal and OpenHands,
approved by the `software-factory-principle-reviewer` subagent.
Related: [software-factory-fundamentals.md](software-factory-fundamentals.md) · roadmap: [my-factory/docs/ROADMAP.md](../my-factory/docs/ROADMAP.md)

| Id | Roadmap step | You learn | Software factory principles | Status |
|---|---|---|---|---|
| module-1 | step 1: ask a remote model through Pi | what a single model call is; tokens and cost | software-factory-principle-8 agent-composed-of-model-harness-tools-and-prompt | done |
| module-2 | step 2: run SSSF's demo | a factory run end to end; envelopes; the run record | software-factory-principle-1 deterministic-code-owns-the-workflow-loop, software-factory-principle-4 typed-validated-results-handed-between-steps, software-factory-principle-9 every-run-event-recorded-while-it-happens | done |
| module-3 | step 3: the spec as failing tests | fixtures, scenarios, property-based tests | software-factory-principle-3 every-step-fails-until-proven-and-runs-need-separate-acceptance | done |
| module-4 | step 4: the factory's plan step | copying and adapting SSSF code with a record in `copied-from-reference.md` | software-factory-principle-1 deterministic-code-owns-the-workflow-loop, software-factory-principle-4 typed-validated-results-handed-between-steps | next |
| module-5 | step 5: build, test, retry | running known commands as code; checking claims; corrections in the same session; write boundaries | software-factory-principle-2 known-commands-run-as-code-not-as-agent-work, software-factory-principle-5 agent-claims-verified-by-checks-after-the-fact, software-factory-principle-6 failures-corrected-inside-the-same-agent-session, software-factory-principle-7 agent-write-boundaries-enforced-by-code-with-rollback | |
| module-6 | step 6: goal reached | factory metrics; no human edits | all | |
| module-7 | step 7: 3 of 5 runs | repeatable runs, one workspace per run | software-factory-principle-9 every-run-event-recorded-while-it-happens | |
| module-8 | step 8: a local model for one role | choosing models per role | software-factory-principle-8 agent-composed-of-model-harness-tools-and-prompt | |
| module-9 | step 9: independent evaluator | judging output quality without gaming | software-factory-principle-3 every-step-fails-until-proven-and-runs-need-separate-acceptance, software-factory-principle-5 agent-claims-verified-by-checks-after-the-fact | |

## How to study each module

1. Recall from scratch: explain the module's software factory principles on a blank page before reading anything.
2. Do the roadmap step; read the code it touches (for SSSF, start with the script and its envelope).
3. Answer the matching [self-check-questions.md](self-check-questions.md); add one question of your own.
4. Record what changed in [decision-log.md](decision-log.md) and anything new in [lessons-learned.md](lessons-learned.md).

## Tasks for later

- task-2 · Turn my-factory into a custom version of SSSF: one factory for many applications, pointed at any spec folder, each run in its own workspace.
- task-3 · Run SSSF as it is once, as a baseline, in its own workspace, installed with the Claude Code skill (`/sssf install`).
- task-1 · Draw the software factory as a concept map in draw.io (spec → factory loop → agent → application → tests → run record → metrics) and score it with the mapper once the mapper exists.
